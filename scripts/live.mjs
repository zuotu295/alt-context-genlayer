import assert from 'node:assert/strict'
import {lab} from './studionet.mjs'

const {deploy, read, tx, delegate, evidence, save} = lab('contracts/alt_context.py')
await deploy([delegate.checksum])
const key = 'application-link'
const get = () => read('get_slot', key)
await tx('define', 'define', [key, 'functional', '["The linked image opens the grant application form."]'], async () => {
  const slot = await get()
  assert.equal(slot.active, 0)
  return slot
})
async function propose(revision, alternative) {
  return tx('propose-' + revision, 'propose', [key, 'Grant applications are open.', alternative], async () => {
    const slot = await get()
    assert.equal(slot.revisions[revision - 1].state, 'PROPOSED')
    return slot
  })
}
async function assess(revision, expected, active) {
  return tx('assess-' + revision, 'assess', [key, revision], async () => {
    const slot = await get()
    assert.equal(slot.revisions[revision - 1].state, expected)
    assert.equal(slot.active, active)
    return slot
  })
}
await propose(1, 'Open the grant application form')
const cleared = await assess(1, 'CLEARED', 0)
await tx('wrong-publisher', 'publish', [key, 1], async () => {
  const slot = await get()
  assert.deepEqual(slot, cleared)
  return slot
}, {expectedError: 'PUBLISHER_REQUIRED'})
const published = await tx('publish', 'publish', [key, 1], async () => {
  const slot = await get()
  assert.equal(slot.active, 1)
  assert.equal(slot.revisions[0].state, 'PUBLISHED')
  return slot
}, {actor: delegate})
await tx('repeat-publish', 'publish', [key, 1], async () => {
  const slot = await get()
  assert.deepEqual(slot, published)
  return slot
}, {actor: delegate, expectedError: 'REVISION_NOT_CLEARED'})
await propose(2, 'Blue circular icon')
const blocked = await assess(2, 'BLOCKED', 1)
await tx('blocked-publish', 'publish', [key, 2], async () => {
  const slot = await get()
  assert.deepEqual(slot, blocked)
  return slot
}, {actor: delegate, expectedError: 'REVISION_NOT_CLEARED'})
evidence.finalReadbacks = [{method: 'get_slot', args: [key], snapshot: blocked}]
save()
