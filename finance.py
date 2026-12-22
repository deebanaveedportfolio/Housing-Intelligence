"""Illustrative annual operating economics, not a forecast."""
def scenario(units=260335, penetration=.10, price=1., variable=.25, fixed=300000):
    served=units*penetration
    return dict(served_units=served, annual_revenue=served*price*12,
                annual_contribution=served*(price-variable)*12-fixed,
                break_even_monthly_price=variable+fixed/(served*12))
if __name__=='__main__':
    for k,v in scenario().items(): print(f'{k}: {v:,.4f}')
