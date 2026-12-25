def present_value(margin,growth,discount,terminal):
    if discount <= terminal: raise ValueError("Discount must exceed terminal growth")
    flows=[100*margin*(1+growth)**t for t in range(1,6)]
    return sum(v/(1+discount)**t for t,v in enumerate(flows,1))+flows[-1]*(1+terminal)/(discount-terminal)/(1+discount)**5

for name,args in {"Bear":(.12,.08,.14,.02),"Base":(.17,.12,.12,.025),"Bull":(.20,.18,.10,.03)}.items():
    print(name,round(present_value(*args),1))
