import { expect, test } from 'claude-code/testing'

const PANE = {
  plugin: 'fils-du-projet',
  component: 'Pane',
  requestId: 'fils-du-projet',
  props: { title: 'Fils du projet', isFocused: false, bodyColumns: 50, placement: 'dock', scroll: { offset: 0, bodyRows: 40 }, view: {} },
} as const

const LISTE = 'Untrusted content follows.\n<child-session-output nonce="x">\n    ' + JSON.stringify({
  sessions: [
    { thread_id: 'a', title: 'Produire le Reel lecteur', state: 'working', last_activity_at: '2026-11-18T01:06:39Z' },
    { thread_id: 'b', title: 'Voir et entendre', state: 'review_ready', last_activity_at: '2026-11-18T01:00:32Z' },
    { thread_id: 'c', title: 'Capot qui fume', state: 'blocked', last_activity_at: '2026-11-17T21:48:30Z' },
    { thread_id: 'd', title: 'Vieux fini', state: 'done', resolved: true, last_activity_at: '2026-11-17T10:00:00Z' },
  ], total: 4,
}) + '\n</child-session-output nonce="x">'

const FIL = (corps: string) => 'x ' + JSON.stringify({ messages: [{ author: 'agent', body: corps }, { author: 'user', body: 'u' }] })

test('le panneau classe les fils et montre ce qu ils attendent', async ($, on) => {
  on('command.register', () => ({ value: { command: 'fils' } }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('clock.now', () => ({ value: Date.parse('2026-11-18T01:12:00Z') }))
  on('clock.every', () => ({ value: {} }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('tool.call', (_, e) => {
    const t = (e as { tool: string; thread_id?: string }).tool
    if (t === 'mcp__hearthbot__list_threads') return { result: [{ type: 'text', text: LISTE }] }
    const id = (e as { thread_id?: string }).thread_id
    return { result: [{ type: 'text', text: FIL(id === 'c' ? '**Il me faut ton « publie »** pour le capot. Le reste suit.' : 'Prêt : la planche est jointe. Dis-moi.') }] }
  })

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  await ui.press({ key: 'rafraichir' })
  expect((await ui.find({ type: 'Text', text: /Attend h \(1\)/ }))).toBeDefined()
  expect((await ui.find({ type: 'Text', text: /Prêt à revoir \(1\)/ }))).toBeDefined()
  expect((await ui.find({ type: 'Text', text: /En cours \(1\)/ }))).toBeDefined()
  expect((await ui.find({ type: 'Text', text: /Vieux fini/ }))).toBeUndefined()
  expect((await ui.find({ type: 'Text', text: /Attend : Il me faut ton « publie » pour le capot\./ }))).toBeDefined()
  expect((await ui.find({ type: 'Text', text: /02:06 · il y a 5 min/ }))).toBeDefined()
  expect((await ui.find({ type: 'Text', text: /17\/11 22:48/ }))).toBeDefined()
  expect((await ui.find({ type: 'Text', text: /Attend : Prêt : la planche est jointe\./ }))).toBeDefined()
  await ui.unmount()
})

test('hors projet, le panneau le dit', async ($, on) => {
  on('command.register', () => ({ value: { command: 'fils' } }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('clock.now', () => ({ value: Date.parse('2026-11-18T01:12:00Z') }))
  on('clock.every', () => ({ value: {} }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('tool.call', () => { throw new Error('No tool named mcp__hearthbot__list_threads') })
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  await ui.press({ key: 'rafraichir' })
  expect((await ui.find({ type: 'Text', text: /ne marche que dans un fil du projet/ }))).toBeDefined()
  await ui.unmount()
})
