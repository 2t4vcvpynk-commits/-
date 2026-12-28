# a toilet one can sit on, and what hangs around it
from apcom import *
CER=M('flat',0xf6f5f1,.10);WPT=M('flat',0xf3f2ee,.28);CHr=M('stel',0xd4d8da,.12,1.);PAPR=M('clot',0xfbfaf6,.95);CARDB=M('flat',0xb08a5c,.9);BKR=M('flat',0x1b1c1e,.4)
def washlet(x,z,ry,tank=1):   # local +z = out from the wall; seat .42 high, its middle .42 out
    with at(x,0,z,ry):
        loft([(.24,.34,.08,0,0,.33),(.25,.36,.09,.03,0,.33),(.23,.34,.09,.16,0,.33),(.30,.44,.14,.30,0,.37),(.365,.50,.17,.375,0,.39),(.37,.505,.175,.392,0,.39),(.33,.45,.155,.394,0,.395),(.28,.38,.13,.385,0,.40)],CER,0,0,0,7,ang=60,cap=(1,0))
        loft([(.27,.37,.13,.385,0,.40),(.23,.31,.11,.30,0,.39),(.15,.20,.07,.215,0,.37)],CER,0,0,0,7,ang=70,cap=(0,0)) if 0 else None
        # the bowl from inside, water at the bottom
        P=[];N=40
        def ring(a,b,y,cz):return [(a*math.cos(2*pi*k/N),y,cz+b*math.sin(2*pi*k/N)*(1.12 if math.sin(2*pi*k/N)>0 else .92)) for k in range(N)]
        R=[ring(.150,.195,.396,.40),ring(.138,.182,.372,.40),ring(.118,.158,.30,.39),ring(.085,.115,.235,.375),ring(.066,.085,.20,.365)];V=[p for r in R for p in r];F=[]
        for i in range(len(R)-1):
            for k in range(N):a=i*N+k;b=i*N+(k+1)%N;F+=[(a,b,b+N),(a,b+N,a+N)]
        add(np.array(V,float),np.array(F),CER,ang=80)
        V=[(0,.232,.375)]+ring(.082,.110,.232,.375);add(np.array(V,float),np.array([(0,(k+1)%N+1,k+1) for k in range(N)]),M('flat',0xbfd4da,.03))
        # seat: a flat ring with a rounded lip
        S=[ring(.190,.240,.396,.402),ring(.196,.246,.408,.402),ring(.190,.240,.420,.402),ring(.166,.212,.424,.402),ring(.138,.180,.416,.402),ring(.132,.174,.400,.402)];V=[p for r in S for p in r];F=[]
        for i in range(len(S)-1):
            for k in range(N):a=i*N+k;b=i*N+(k+1)%N;F+=[(a,a+N,b+N),(a,b+N,b)]
        add(np.array(V,float),np.array(F),WPT,ang=60)
        # lid, up against the tank
        with at(0,.44,.165,0,1,-1.42):loft([(.37,.46,.17,0,0,.23),(.385,.475,.18,.006,0,.23),(.38,.47,.175,.018,0,.23),(.33,.42,.15,.024,0,.23)],WPT,0,0,0,6)
        loft([(.40,.17,.04,.39,0,.10),(.41,.17,.045,.41,0,.10),(.41,.16,.045,.45,0,.095),(.38,.12,.04,.475,0,.085)],WPT,0,0,0,4)
        if tank:loft([(.38,.17,.03,.46,0,.095),(.39,.18,.035,.50,0,.095),(.40,.185,.035,.86,0,.095)],CER,0,0,0,4);loft([(.41,.195,.035,.86,0,.097),(.41,.195,.035,.885,0,.097),(.37,.155,.03,.895,0,.097)],CER,0,0,0,5);box(.02,.02,.05,CHr,-.205,.79,.17,.004);tube([(-.205,.79,.195),(-.255,.785,.195)],.007,CHr,7,3)
def paper(x,z,ry,y=.74):
    with at(x,y,z,ry):
        box(.30,.018,.11,CHr,0,.075,.06,.004);[(cyl(.052,.052,.105,PAPR,s*.075,0,.065,22,.004,(0,0,pi/2)),cyl(.02,.02,.108,CARDB,s*.075,0,.065,12,.001,(0,0,pi/2)),box(.095,.055,.0014,PAPR,s*.075,-.058,.115,0)) for s in(-1,1)]
def panel(x,z,ry,y=.98):   # buttons of the washlet
    with at(x,y,z,ry):
        box(.23,.095,.022,WPT,0,0,.012,.006);[(cyl(.011,.011,.006,M('flat',c,.35),-.085+i*.036,.012,.025,14,.001,(pi/2,0,0)),box(.018,.003,.001,GRD,-.085+i*.036,-.012,.0235,0)) for i,c in enumerate((0xd8502a,0x3f8ad0,0xe07aa0,0x4aa870,0x9aa2a8))];box(.060,.030,.006,M('flat',0x3f8ad0,.3),.078,.020,.024,.003)
def basin(x,y,z,ry,s=1):   # an oval bowl let into a counter, its tap and the soap
    with at(x,y,z,ry,s):
        N=36;ring=lambda a,b,q:[(a*math.cos(2*pi*k/N),q,.26+b*math.sin(2*pi*k/N)) for k in range(N)];R=[ring(.205,.150,.004),ring(.215,.160,.012),ring(.205,.150,.014),ring(.190,.136,-.002),ring(.165,.115,-.075),ring(.085,.06,-.112),ring(.02,.02,-.116)];V=[p for r in R for p in r];F=[]
        for i in range(len(R)-1):
            for k in range(N):a=i*N+k;b=i*N+(k+1)%N;F+=[(a,a+N,b+N),(a,b+N,b)] 
        add(np.array(V,float),np.array(F),CER,ang=70);cyl(.021,.021,.003,CHr,0,-.113,.26,18)
        S=[ring(.205,.150,.0135),ring(.218,.163,.004),ring(.205,.152,-.05),ring(.150,.108,-.112),ring(.135,.095,-.120)];V=[p for r in S for p in r];F=[]
        for i in range(len(S)-1):
            for k in range(N):a=i*N+k;b=i*N+(k+1)%N;F+=[(a,b,b+N),(a,b+N,a+N)]
        add(np.array(V,float),np.array(F),CER,ang=70);cyl(.024,.026,.012,CHr,0,-.114,.070,18);tube([(0,-.115,.070),(0,.11,.070),(0,.150,.09),(0,.155,.16),(0,.135,.195)],.0125,CHr,10,5);box(.012,.012,.07,CHr,.03,-.02,.070,.004)
