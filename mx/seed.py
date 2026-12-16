"""Ejecutar una vez desde odoo shell sobre la base nueva del piloto."""
import json
from odoo import Command

secrets = json.load(open('/pilot/local.json'))
company = env.company
assert company.country_id.code == 'MX' and company.currency_id.name == 'MXN'
if not company.chart_template:
    env['account.chart.template'].try_loading('mx', company)
assert company.chart_template == 'mx'
company.l10n_mx_cfdi_auto = False
env['l10n_mx_cfdi.cfdi_service'].create({
    'provider': 'facturama', 'sandbox_mode': True, 'name': 'Facturama • Sandbox',
})
env['res.users'].with_context(no_reset_password=True).create({
    'name': 'Caja piloto', 'login': 'caja@motorace.test', 'password': secrets['cashier'],
    'lang': 'es_MX', 'tz': 'America/Cancun',
    'group_ids': [Command.set([env.ref('base.group_user').id, env.ref('point_of_sale.group_pos_user').id])],
})
config = env['pos.config'].search([], limit=1)
if not config:
    config = env['pos.config'].create({'name': 'MotoRace MX'})
config.name = 'MotoRace MX'
assert config.payment_method_ids, 'Faltan métodos de pago'
for code, name, price, sat, unit, kind in [
    ('000100000004', 'Filtro de aire de prueba', 100, '40161505', 'H87', 'consu'),
    ('000100000005', 'Servicio de taller de prueba', 200, '78181500', 'E48', 'service'),
]:
    product = env['product.product'].create({
        'name': name, 'barcode': code, 'type': kind, 'available_in_pos': True,
        'list_price': price, 'is_storable': kind == 'consu',
        'l10n_mx_cfdi_product_code_id': env.ref('l10n_mx_catalogs.c_clave_prod_serv_' + sat).id,
        'l10n_mx_cfdi_product_measurement_unit_id': env.ref('l10n_mx_catalogs.c_clave_unidad_' + unit).id,
    })
    if product.is_storable:
        env['stock.quant']._update_available_quantity(product, config.picking_type_id.default_location_src_id, 12)
print(company.name, company.chart_template, config.name, config.payment_method_ids.mapped('name'))
env.cr.commit()
