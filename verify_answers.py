from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import re, sys

source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('GET303_Engineering_Economics.tex')
text = source.read_text(encoding='utf-8')
lectures, review=text.split(r'\chapter{Model Questions and Worked Answers}')
refs=[(int(a),int(b)) for a,b in re.findall(r'\\slides\{(\d+) to (\d+)\}',lectures)]
assert len(refs)==13 and [n for a,b in refs for n in range(a,b+1)]==list(range(2,82)),refs
assert [int(n) for n in re.findall(r'\\slides\{(\d+)\}',review)]==[7+6*k for k in range(13)]
review_chapters=re.split(r'\\section\{Week \d+: [^}]*\}',review)[1:]
for n,s in enumerate(review_chapters,1):
    qs=[int(k) for k in re.findall(r'\\question\{(\d+)\}',s)]
    for q in re.findall(r'\\begin\{example\}\[Questions? ([\d, and]+)\]',s):
        qs.extend(int(k) for k in re.findall(r'\d+',q))
    assert sorted(qs)==[1,2,3,4],(n,qs)
print('Coverage: 13 lecture weeks, slides 2 through 81, 52/52 model questions; slide 1 used on the title page.')

checks=[]
def approx(actual, expected, label, places='0.01'):
    a=D(actual).quantize(D(places),rounding=ROUND_HALF_UP)
    b=D(str(expected))
    assert a==b, (label,a,b)
    checks.append((label,str(a)))

i=D('.10'); g=1+i

def val(cfs):
    # Accumulate any prior balances one period at a time, then discount once.
    bal=D(0)
    for c in cfs: bal=bal*g+D(c)
    return bal/(g**(len(cfs)-1))

def discount_cost(first, y, n, salvage=0, extra=None):
    d=[y]*n
    d[-1]-=salvage
    for year,x in (extra or {}).items(): d[year-1]+=x
    return val([first]+d)

def ledger(principal, rate, years, simple=False):
    bal=D(principal)
    for _ in range(years): bal+=D(rate)*(D(principal) if simple else bal)
    return bal

approx(480000+3*190000,'1050000','pump repair')
approx(960000+3*60000,'1140000','pump replacement')
approx((960000-480000)-3*(190000-60000),'90000','repair savings')
approx(120*(12000-7000)-300000,'300000','fabrication operating profit')
approx((250000//100+2500)*100,'500000','machining total cost')
approx(250000//100+2500,'5000','machining average cost')
approx(sum(D(x)*D('1.1') for x in (450000,260000,180000,110000)),'1100000','capital budget')
for year,r,e,b in zip((1,2,3),(420000,870000,1530000),(1000000,1100000,1200000),(-580000,-230000,330000)):
    approx(r-e,b,f'cumulative equipment balance in Year {year}')
approx(ledger(300000,'.12',3,True),'408000','simple interest')
approx(ledger(300000,'.12',3),'421478.40','compound interest')
approx(ledger(300000,'.12',3)-ledger(300000,'.12',3,True),'13478.40','compound advantage')
approx((ledger(1000,'.01',12)/1000-1)*100,'12.6825','effective annual rate','0.0001')
approx(val([0,200000,200000,200000]),'497370.40','ordinary annuity present worth')
approx(val([-1000000,400000,400000,600000]),'145003.76','lecture NPV')
pump_a=discount_cost(1200000,320000,5)
pump_b=discount_cost(1800000,130000,5,200000)
approx(pump_a,'2413051.77','pump A present cost')
approx(pump_b,'2168618.02','pump B present cost')
approx(pump_a-pump_b,'244433.75','pump B present savings')
approx(120*8000,'960000','break-even sales')
assert 120*8000 == 360000+120*5000
approx(150*8000-(360000+150*5000),'90000','profit at 150 units')
approx(D(3)+D(900000-200000-300000-350000)/400000,'3.125','payback interpolation','0.001')
assert [-900000+sum((200000,300000,350000,400000)[:k]) for k in (3,4)]==[-50000,350000]
approx(D(1200000-200000)/5,'200000','straight-line depreciation')
approx(200000+2*D(1200000-200000)/5,'600000','book value after Year 3')
keep=discount_cost(0,300000,3,100000)
buy=discount_cost(970000-360000,75000,3,260000)
approx(keep+360000,'1030924.12','defender opportunity-cost value')
approx(buy+360000,'961172.05','challenger opportunity-cost value')
approx(keep-buy,'69752.07','challenger advantage')
approx(D(10000)/112,'89.29','purchasing power at 12% inflation')
approx(D(600)/112,'5.36','real rate at 18% nominal and 12% inflation')
approx(1000*1300,'1300000','initial local bill')
approx(1000*1500,'1500000','new local bill')
approx(D(1500-1300)/13,'15.38','exchange-rate rise in percent')
diesel=discount_cost(2000000,1050000,5,200000)
solar=discount_cost(4500000,240000,5,450000,{3:800000})
approx(diesel,'5856141.84','diesel present cost')
approx(solar,'5731426.07','solar present cost')
approx(diesel-solar,'124715.77','solar present cost savings')
approx(D(1050000)-(diesel-solar)/val([0,1,1,1,1,1]),'1017100.29','diesel annual tie cost')
# Tutorial numerical questions other than references to the lecture examples.
approx(150*(9000-4500)-280000,'395000','tutorial profit')
approx(200000+80*3000,'440000','tutorial total cost')
approx(D(200000)/80+3000,'5500','tutorial average cost')
approx(-500000+3*200000,'100000','tutorial Year 3 cumulative cash')
approx(ledger(500000,'.08',4,True),'660000','tutorial simple interest')
approx(ledger(500000,'.08',4),'680244.48','tutorial compound interest')
approx(ledger(800000,'.10',2),'968000','tutorial future value')
approx(val([0,0,0,1331000]),'1000000','tutorial single present value')
approx(val([0,100000,100000]),'173553.72','tutorial annuity present value')
approx(val([-600000,300000,300000,300000]),'146055.60','tutorial NPV')
approx(1+D(1500000-1200000)/1200000,'1.25','tutorial benefit-cost ratio')
approx(D(400000)/(10000-6000),'100','tutorial break-even 1')
approx(D(1000000)/250000,'4','tutorial constant cash payback')
approx(D(180000)/9000,'20','tutorial ROI percent')
approx(D(800000-100000)/7,'100000','tutorial depreciation')
approx(100000+3*D(800000-100000)/7,'400000','tutorial book value')
approx(D(10000)/110,'90.91','tutorial purchasing power')
approx(2000*1400,'2800000','tutorial local cost A')
approx(2000*1600,'3200000','tutorial local cost B')
approx(D(300000)/(7500-4500),'100','tutorial break-even 2')
for label,a in checks: print(label+': '+a)
print(f'PASS: {len(checks)} independently recalculated headline numeric outputs.')
