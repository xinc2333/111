"""The release rolls keep all their own timed ink, captions and sources.
Only the physical sets, film track and optical transitions change here.
"""
from pathlib import Path
from types import FunctionType
from scenes.montage import Montage
from scenes.baton import Baton
from scenes import post_10

HERE=Path(__file__).resolve().parent
def pieces(filename):
    chunks=(HERE/filename).read_text(encoding='utf8').split('// !')[1:]
    return dict(piece.split('\n',1) for piece in chunks)
def replace(src,a,b):
    assert src.count(a)==1,a
    return src.replace(a,b,1)
def span(src,a,b,new):
    start=src.index(a)
    return src[:start]+new+'\n'+src[src.index(b,start):]
def shared():
    return (HERE/'materials.glsl').read_text(encoding='utf8')+'\n'

class RefinedNine(Montage):
    def material(self,k):
        src=super().material(k)
        hook=pieces('nine.glsl')
        # Front-face grazing reflection, dark broadband coating and edge
        # refraction. The original terminal ink remains live at every shutter.
        src=replace(src,'c=mix(c,ink9(q+mid,c),aa9(d)*(1.-away));',
            '''vec2 bend=q*(1.-.0038*gauss(d+2.,15.));
    c=mix(c,ink9(bend+mid,c),aa9(d)*(1.-away));
    c=imGlass(c,q,face+13.,-449.+153.*sin(T*.97),.895*vis);
    c+=bronze*vis*(.29+.18*bounce)*gauss(casing+4.,1.62);
    c+=ivory*vis*.21*gauss(face+12.,1.12)*gauss(q.y+357.,83.);''')
        src=replace(src,'vec3 out9=mix(stock,image,aa9(film));',
            '''stock=imStock(stock,page,cut,T-126.);
        image*=.962+.073*gauss(q.x+.27*q.y+139.-104.*cos(T*.96),422.);
        vec3 out9=mix(stock,image,aa9(film));
        out9+=ivory*.037*gauss(film+1.,1.4);''')
        src=replace(src,'q.x/=1.+q.x*.000102;','q.x=(q.x+9.)/(.958+q.x*.000089);')
        src=replace(src,'float root=gauss(x,1.3)',hook['meter']+'\n    float root=gauss(x,1.3)')
        src=replace(src,'face*=1.-.52*line;','face*=1.-.52*line;\n'+hook['scale'])
        src=replace(src,'c+=bronze*(.34*gauss(xy.y-595.',
            'c=imGlass(c,local,die,q.x*.06+341.+111.*sin(T*1.23),.721*lift);\n    c+=bronze*(.34*gauss(xy.y-595.')
        # Lens on each abacus, then the last marble opens out into the gate.
        src=replace(src,'c=mix(c,shell,aa9(d)*advance);',
            '''shell=imGlass(shell,v,d+15.,114.*cos(T*1.33)+99.*(j-.5),.56);
        c=mix(c,shell,aa9(d)*advance);''')
        src=span(src,'        vec2 uv=xy-vec2(1237.,429.);','    }\n    if(T>147.397',hook['opening'])
        src=replace(src,'float stripe=gauss(q.x-2304.',hook['film']+'    float stripe=gauss(q.x-2304.')
        src=replace(src,'c+=col*fly*(.25*gauss(mid,124.)+.76*freq*freq*gauss(mid,109.)*ribs);',hook['sound'])
        src=replace(src,'gauss(b,1.75)*.63+gauss(b,8.)*.061','gauss(b,1.41)*.287+gauss(b,7.)*.029')
        src=replace(src,'1.41*ivory*gauss(scan,12.)','1.02*ivory*gauss(scan,7.)')
        src=replace(src,'reverse=reverse*(1.-exam.a)+exam.rgb;',
            'reverse=imStock(reverse,v*423.,d*403.,T-147.);\n    reverse=reverse*(1.-exam.a)+exam.rgb;')
        src=replace(src,'float root=1.-step(.36,diamond);',hook['arena']+'    float root=1.-step(.36,diamond);')
        src=replace(src,'vec2 look=clamp(sheet/',hook['leaf']+'    vec2 look=clamp(sheet/')
        src=replace(src,'c+=bronze*.624*gauss(back,1.2);',hook['pen'])
        src=replace(src,'c*=.23+.78*gauss(length(p),811.);','c*=.29+.77*gauss(length(p),869.);')
        src=replace(src,'117.*streak,117.)*.83;','117.*streak,117.)*.084;')
        src=replace(src,'bond=bond*(1.-tx.a)+tx.rgb;',
            'bond=imStock(bond,q,d,T-149.);\n    bond=bond*(1.-tx.a)+tx.rgb;')
        src=replace(src,'leaf*=1.-.11*gauss(q.x-63.,13.);',
            'leaf=imStock(leaf,q,d,T-157.);\n        leaf*=1.-.11*gauss(q.x-63.,13.);')
        src=replace(src,'c+=fire*focus*.312+ivory*gauss(length(screen),47.)*.312;',
            '''c+=bronze*.202*focus+ivory*.084*gauss(length(screen),63.);
    c+=bronze*gauss(screen.x-41.,231.)*gauss(screen.y-33.,412.)*.092;''')
        src=replace(src,'c+=bronze*flare9*.734*dive;','c+=bronze*flare9*.214*dive;')
        src=replace(src,'card*=1.-.42*gauss(d+.044,.0023);',
            '''card*=.964+.137*imPaper(p*vec2(369.,443.)+id*186.)-.39*gauss(d+.044,.0023);
        card*=1.-.064*gauss(p.x+.221,.017);''')
        # The same exam page pivots along its long edge into the score sheet.
        src=span(src,'        float gate=ramp(149.224','        float rise=ramp(154.59',
            '''        float gate=ramp(149.153,149.563,T);
        vec2 q=rot(.046)*(xy-vec2(960.,490.));
        float fold=q.x+.291*q.y+2734.*gate-1367.;
        float turn=S(-92.,92.,fold);
        vec3 result=answer9(xy+m*.027*impact,sky);
        float bend=sin(pi*gate);
        c=mix(c,result,turn);
        c*=1.-.197*bend*gauss(fold+52.,64.);
        c+=ivory*bend*(.25*gauss(fold,1.86)+.081*gauss(fold-41.,38.));
''')
        return shared()+src

def _press_ease(start,stop,s):
    # Keep the timed original printing instructions intact and reserve a
    # single clear shutter between the two editions on the same paper.
    if (start,stop)==(174.765,175.031):stop=174.961
    if (start,stop)==(174.91,175.115):start=174.982
    return post_10.ease(start,stop,s)

class RefinedTen(Baton):
    press=FunctionType(post_10.press.__code__,dict(vars(post_10),ease=_press_ease))
    def title(self,s):
        if 174.762<s<175.118:
            self.press(s)
            return
        if 172.01<s<172.61:
            end=s+.108*post_10.ease(172.01,172.224,s)
            begin=s-.058*(1.-post_10.ease(172.384,172.61,s))
            if end<172.392:post_10.opus(self,end)
            if begin>172.292:post_10.press(self,begin)
            return
        super().title(s)
    def material(self,k):
        src=super().material(k)
        hook=pieces('ten.glsl')
        src=replace(src,'float cam=length(q-vec2(0.,-367.))-6.;',hook['ui']+'    float cam=length(q-vec2(0.,-367.))-6.;')
        src=replace(src,'c+=ivory*alpha*(.055*streak+.019*noise(q*.532))*(1.-S(-1.,.4,d));',hook['panel'])
        # Partition each original pane about the moving mullion. There are
        # no overlapping quads, and no second drawing of a line of code.
        src=span(src,'    vec2 grid2=step(vec2(0.),local);','    vec2 wh=mix(',
            '''    float leading=1.-.5*sp;
    vec2 at=local/sub+.5;
    vec2 grid2=step(vec2(leading),at)*step(.015,sp);
    vec2 extent=max(vec2(.008),mix(vec2(leading),vec2(.5*sp),grid2))*sub;
    vec2 leaf=(at-grid2*leading)*sub-.5*extent;
    vec2 primary=local+sub*.25*sp;
    vec2 primarySize=sub*leading;
    float aperture=min(extent.x,extent.y);''')
        src=replace(src,'float d=rounded(leaf,wh*extent,4.+5.*teamPage-3.*sp);',
            'float d=rounded(leaf,wh*extent,min(.31*aperture,4.+5.*teamPage-3.*sp));')
        src=replace(src,'d=min(d,leader);','alpha*=ramp(5.,26.,aperture);')
        src=span(src,'    vec3 panel=mix(vec3(.056,.043,.037),job.rgb,','    panel+=vec3(.037,.024,.015)',
            '''    float visibility=max(1.-max(grid2.x,grid2.y),ramp(.59,.955,sp));
    vec3 panel=mix(vec3(.043,.039,.034),job.rgb,visibility);
    panel+=bronze*.31*gauss(d+2.73,.7)*sin(pi*sp);''')
        src=replace(src,'float fold=leaf.y+.371*leaf.x-595.', 'float fold=local.y+.371*local.x-595.')
        src=replace(src,'vec3 color=mix(card,panel,turn);',
            '''float grain=imPaper(local);
    card*=.981+.069*grain+.023*gauss(local.x+local.y*.73+57.,57.);
    panel*=vec3(1.084,1.074,1.078);
    vec3 color=mix(card,panel,turn);''')
        src=span(src,'    sheet*=curve*(.784','    float b=ramp(173.199',hook['press'])
        src=replace(src,'sheet+=ivory*.076*top;',hook['book'])
        src=replace(src,'vec2 p=q/(.876+.124*appear);',
            '''float angle=.5*pi*appear;
    float extent=.041+.959*sin(angle);
    vec2 p=q/(.876+.124*appear);
    p.x/=extent;
    p.y/=1.+.133*cos(angle)*abs(p.x)/842.;
    p.y+=(.08*abs(p.x)-44.*gauss(abs(p.x)-442.,217.))*cos(angle);''')
        src=replace(src,'c=mix(c,gazette(xy,desk),ramp(172.155,172.502,T));',
            '''{
        float openBook=ramp(172.155,172.502,T);
        float edge=abs(xy.x-960.)-847.*(.041+.959*sin(.5*pi*openBook))*(.876+.124*openBook);
        float expose=mix(1.-S(1.,28.,edge),1.,ramp(.28,.87,openBook));
        float halo=sin(pi*openBook);
        c*=1.-.68*gauss(edge-15.,64.)*halo;
        c=mix(c,gazette(xy,desk),expose*ramp(.00,.14,openBook));
        c+=bronze*.129*gauss(edge,33.)*halo*gauss(xy.y-487.,342.);
    }''')
        return shared()+src
