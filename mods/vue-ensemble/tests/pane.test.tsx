import { expect, mock, test } from 'claude-code/testing'

const PANE = {
  plugin: 'vue-ensemble',
  component: 'Pane',
  requestId: 'vue-ensemble',
  props: { title: 'Under the Hood', isFocused: false, bodyColumns: 50, placement: 'dock', scroll: { offset: 0, bodyRows: 40 }, view: {} },
} as const

const SORTIE = [
  '@@@ depot', '/repo (origin/main)',
  '@@@ commit', '2026-10-29T20:30:00Z',
  '@@@ statut episodes/en_ep09_warmup/statut.json', '{"etape":"video_validee","publish_at":"2099-10-30T12:00:00Z"}',
  '@@@ statut episodes/en_ep08_differential/statut.json', '{"etape":"video_validee","publish_at":"2026-10-29T16:00:00Z"}',
  '@@@ statut episodes/en_ep10_abs/statut.json', '{"etape":"script"}',
  '@@@ statut episodes/en_ep09_heat/statut.json', '{"etape":"abandonne"}',
  '@@@ attente', '# À faire', '- Répondre « ok #30 »',
  '@@@ stats', 'date_publication,episode,plateforme,jour,vues,pct_regarde,partages', '2026-10-29,en_ep07_pretensioner,instagram,J+2,3006,40,0',
  '@@@ journal',
].join('\n')

test('le panneau montre attente, en cours, programmé et stats', async ($, on) => {
  mock.clock(on, { now: Date.parse('2026-10-29T20:40:00Z') })
  on('command.register', () => ({ value: { command: 'vue' } }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('process.run', () => ({ value: { exitCode: 0, stdout: SORTIE, stderr: '', isStdoutTruncated: false, isStderrTruncated: false } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  await $.command.run({ command: 'vue', args: '' })

  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    expect((await ui.find({ type: 'Text', text: /ok #30/ }))?.text).toBe('• Répondre « ok #30 »')
    expect((await ui.find({ type: 'Text', text: /ép\. 10/ }))?.text).toContain('abs · texte')
    expect((await ui.find({ type: 'Text', text: /warmup/ }))?.text).toContain('13 h 00')
    expect((await ui.find({ type: 'Text', text: /differential/ }))?.text).toContain('17 h 00')
    expect(await ui.find({ type: 'Text', text: /heat/ })).toBeUndefined()
    expect((await ui.find({ type: 'Text', text: /3006 vues/ }))?.text).toContain('40 % regardé')
    await ui.unmount()
  }
})
