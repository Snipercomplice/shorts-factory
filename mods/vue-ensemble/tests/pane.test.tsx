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
  '@@@ statut episodes/en_hn02_eyes/statut.json', '{"etape":"rendu"}',
  '@@@ statut episodes/fr_ep01_moteur/statut.json', '{"etape":"voix"}',
  '@@@ attente', '# À faire', '- Répondre « ok #30 »',
  '@@@ stats', 'releve,episode,plateforme,heures,vues,portee,duree_moy_s,partages,enregistrements,likes,commentaires,erreur',
  '2026-10-29T18:00+00:00,en_ep07_pretensioner,instagram,40.0,2900,2000,10,3,1,50,2,',
  '2026-10-29T20:00+00:00,en_ep07_pretensioner,instagram,42.0,3006,2100,11,4,2,55,2,',
  '2026-10-29T20:00+00:00,en_ep06_ac,instagram,200.0,900,700,9,0,0,10,0,',
  '@@@ abonnes', 'releve,plateforme,abonnes,erreur',
  '2026-10-28T20:00+00:00,instagram,66,', '2026-10-29T20:00+00:00,instagram,82,', '2026-10-29T20:00+00:00,facebook,4,',
  '@@@ tournee', 'derniere 2026-10-29T20:28:00Z', 'tracebacks 0', 'synchro bloquee',
  'alerte en_ep03_speed : créneau 2026-10-22T18:00:00Z raté de 24 days, 17:46:00, non publié. Réassigner un créneau puis relancer.',
  'alerte en_ep03_speed : créneau 2026-10-22T18:00:00Z raté depuis plus de 6 h, non publié sur Facebook.',
  'ecart 0\t2', 'ytapi attente',
  '@@@ journal',
].join('\n')

test('le panneau montre attente, en cours, programmé, stats, abonnés et tournée', async ($, on) => {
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
    expect((await ui.find({ type: 'Text', text: /3006 vues/ }))?.text).toBe('ep07_pretensioner · instagram 42 h : 3006 vues, 4 partages, 2 enreg.')
    expect((await ui.find({ type: 'Text', text: /ep06_ac/ }))?.text).toContain('J+8')
    expect((await ui.find({ type: 'Text', text: /hn 2/ }))?.text).toContain('eyes · vidéo')
    expect((await ui.find({ type: 'Text', text: /FR 1/ }))?.text).toContain('moteur · voix')
    expect((await ui.find({ type: 'Text', text: /^Instagram/ }))?.text).toBe('Instagram : 82 (+16 en 24 h)')
    expect((await ui.find({ type: 'Text', text: /^Facebook/ }))?.text).toBe('Facebook : 4')
    expect((await ui.find({ type: 'Text', text: /Synchro bloquée/ }))?.text).toContain('⚠')
    expect((await ui.findAll({ type: 'Text', text: /en_ep03_speed/ })).length).toBe(1)
    expect((await ui.find({ type: 'Text', text: /Dernier passage/ }))?.text).toContain('il y a 12 min')
    expect((await ui.find({ type: 'Text', text: /^Clone/ }))?.text).toBe('Clone : 0 commit(s) à pousser, 2 en retard')
    expect((await ui.find({ type: 'Text', text: /^YouTube/ }))?.text).toContain('audit Google en attente')
    await ui.unmount()
  }
})
