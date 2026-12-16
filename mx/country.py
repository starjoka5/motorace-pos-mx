import json
secrets = json.load(open('/pilot/local.json'))
env.company.write({'country_id':env.ref('base.mx').id,'currency_id':env.ref('base.MXN').id,'name':'MotoRace MX Piloto','zip':'77500'})
env.ref('base.user_admin').write({'login':'supervision@motorace.test','password':secrets['admin'],'lang':'es_MX','tz':'America/Cancun'})
env.cr.commit()
