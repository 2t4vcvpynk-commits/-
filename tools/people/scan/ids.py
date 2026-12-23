import re
NAMES=open('/tmp/claude-0/-home-user--/81cad4fa-da89-5390-8ee5-81bc56483e01/scratchpad/rb/names.txt').read().split()
def sid(n):
    a,b,c=re.match(r'(\w+?)_(?:(Female|Male|Adult|Child)_)?(\d+)$',n).groups() if 0 else (n.split('_')+[''])[:3]
    p=n.split('_');m={'Female_Adult':'f','Male_Adult':'m','Business_Female':'bf','Business_Male':'bm','Medical_Female':'nf','Medical_Male':'nm','Police_Male':'pm','Security_Male':'sm','Sports_Male':'sp','Gardener_Male':'gm','Male_Child':'c'}[p[0]+'_'+p[1]]
    return m+str(int(p[2]))
ID={n:sid(n) for n in NAMES}
