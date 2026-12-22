"""Illustrative CAD scenarios; no actual EliseAI costs or eligible-unit counts.
Annual average paid units; year-end cash flows; no terminal value, tax or working capital.
"""
SCENARIOS = {'Standalone Toronto': [260335, 2, 5, 10, 1, 0.25, 300000, 500000, 0, 12], 'Integrated downside': [250000, 2, 5, 10, 1, 0.35, 300000, 500000, 45000, 12], 'Integrated base': [500000, 2, 5, 10, 1.5, 0.25, 200000, 350000, 45000, 12], 'Integrated upside': [750000, 3, 8, 15, 1.75, 0.25, 200000, 350000, 45000, 12]}
def scenario(values):
    eligible,a1,a2,a3,price,variable,fixed,build,pilot,discount=values
    r=discount/100
    units=[eligible*a/100 for a in (a1,a2,a3)]
    revenue=[u*price*12 for u in units]
    cash=[u*(price-variable)*12-fixed for u in units]
    factor=sum(u*12/(1+r)**t for t,u in enumerate(units,1))
    fixed_pv=sum(fixed/(1+r)**t for t in (1,2,3))
    return dict(units=units,revenue=revenue,cash=cash,npv=-build-pilot+sum(v/(1+r)**t for t,v in enumerate(cash,1)),npv_price=variable+(build+pilot+fixed_pv)/factor if factor else None, operating_price=variable+fixed/(12*units[-1]) if units[-1] else None)
if __name__=='__main__':
    for name,values in SCENARIOS.items(): print(name,scenario(values))
