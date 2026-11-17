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
  '@@@ statut episodes/en_ep57_handbrake/statut.json', '{"etape":"video_validee","publish_at":"2026-10-29T18:00:00Z","accents":"A1-A9"}',
  '@@@ attente', '# À faire', '- Répondre « ok #30 »',
  '@@@ stats', 'releve,episode,plateforme,heures,vues,portee,duree_moy_s,partages,enregistrements,likes,commentaires,erreur',
  '2026-10-29T18:00+00:00,en_ep07_pretensioner,instagram,40.0,2900,2000,10,3,1,50,2,',
  '2026-10-29T20:00+00:00,en_ep07_pretensioner,instagram,42.0,3006,2100,11,4,2,55,2,',
  '2026-10-29T20:00+00:00,en_ep06_ac,instagram,200.0,900,700,9,0,0,10,0,',
  '2026-10-29T20:00+00:00,en_ep57_handbrake,instagram,2.6,5000,4000,15,10,4,80,9,',
  '@@@ accroche', 'releve,episode,heures,metrique,valeur', '2026-10-29T20:00+00:00,en_ep57_handbrake,2.6,reels_skip_rate,24',
  '@@@ references', 'releve,episode,plateforme,heures,vues,portee,duree_moy_s,partages,enregistrements,likes,commentaires,erreur',
  '2026-11-14T22:00+00:00,en_ep44_jumpstart,instagram,2.5,3100,2500,22,1,1,40,1,',
  '2026-11-15T00:00+00:00,en_ep44_jumpstart,instagram,4.5,9000,7000,22,5,5,90,3,',
  '@@@ echeances', 'instagram 2026-09-01T00:00:00+00:00', 'audit 2026-10-27', 'uploadpost 2026-10-28T20:04:24.750634',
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
  const sortie = await $.command.run({ command: 'vue', args: '' })
  const texte = JSON.stringify(sortie)
  expect(texte).toContain('**Test A7-A9**')
  expect(texte).toContain('Instagram : 82 (+16 en 24 h)')
  expect(texte).toContain('⚠ Synchro bloquée')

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
    // test A7-A9 : skip 24 ✓, partages 2,0 ‰ ✓, commentaires 9 / médiane 2 = ×4,5 ✓
    expect((await ui.find({ type: 'Text', text: /ep57_handbrake \(/ }))?.text).toBe('ep57_handbrake (3 h, 5000 vues) · skip 24 % ✓ · partages 2.0 ‰ ✓ · commentaires ×4.5 ✓')
    expect((await ui.find({ type: 'Text', text: /^ep57_handbrake : 5000 vues à 2.6 h/ }))).toBeDefined()
    expect((await ui.find({ type: 'Text', text: /^la pince/ }))?.text).toBe('la pince en avait 3100 à 2.5 h → au-dessus')
    expect((await ui.find({ type: 'Text', text: /Jeton Instagram/ }))?.text).toMatch(/^⚠ Jeton Instagram : expire le .* \(dans 1 j\)$/)
    expect((await ui.find({ type: 'Text', text: /Audit YouTube/ }))?.text).toBe('Audit YouTube : envoyé il y a 2 j, réponse attendue par mail')
    expect((await ui.find({ type: 'Text', text: /Upload-Post : quota/ }))?.text).toMatch(/28\/11 \(dans 30 j\)$/)
    await ui.unmount()
  }
})
