CHAMPS = {
    'website.page': ['arch_db', 'website_meta_title', 'website_meta_description'],
    'website.menu': ['name'],
    'product.template': ['name', 'description_sale', 'description_ecommerce'],
    'product.public.category': ['name'],
    'product.attribute': ['name'],
    'product.attribute.value': ['name'],
    'product.tag': ['name'],
}
if lang not in ['fr_FR', 'en_GB', 'it_IT']:
    raise UserError('Langue refusée')
if action_type == 'installer':
    langue = env['res.lang'].with_context(active_test=False).search([('code', '=', lang)])
    env['base.language.install'].create({'lang_ids': [Command.set(langue.ids)], 'overwrite': False}).lang_install()
    ai['result'] = 'Langue installée : ' + lang
else:
    if field_name not in CHAMPS.get(model_name, []):
        raise UserError('Champ refusé')
    dico = {t['src']: t['dst'] for t in terms if t['dst']}
    options = {'source_lang': source_lang} if source_lang else {}
    bilan = []
    for rec in env[model_name].browse(ids).exists():
        cible = rec.view_id if model_name == 'website.page' else rec
        avant = cible.with_context(lang='de_CH')[field_name]
        if action_type == 'ecrire' and avant:
            if field_name in ['arch_db', 'description_ecommerce']:
                cible.update_field_translations(field_name, {lang: dico}, **options)
            elif avant in dico:
                cible.with_context(lang=lang).write({field_name: dico[avant]})
            cible.invalidate_recordset([field_name])
            if cible.with_context(lang='de_CH')[field_name] != avant:
                raise UserError('Le texte allemand aurait changé, rien n\'est enregistré')
        bilan.append({'id': rec.id, 'de': str(avant or ''), 'traduit': str(cible.with_context(lang=lang)[field_name] or '')})
    ai['result'] = str(bilan)
