"""Composite the returning refrain."""
from .undertow import *
from .house import reveal
from . import post_10

class Montage(Stereo):
    def material(self,k):
        src=super().material(k)
        # The camera now follows the paper across the rest, without an iris.
        src=src[:src.index('vec3 render(')]
        src=src[:src.index('    vec2 center=xy-vec2(960.,485.);')]+ '    return c;\n}\n'+src[src.index('// Oblique perspective'):]
        return '\n'.join([src,code('archive_light.glsl'),code('hinge_08.glsl'),code('reprise_09.glsl')])
    def title(self,s):
        super().title(s)
        # Keep the archive print on the writing desk as the ink recedes.
        if 157.871<s<159.46:
            h=ease(157.696,158.242,s)
            g=ease(158.127,158.235,s)*(1.-ease(158.873,159.159,s))
            col=(.091,.058,.034)
            a=self
            # A leaf from the archive with a cut copper ornament. Its
            # punctuation is aligned to the terminal insertion point.
            a.text('?',758,439-133*(1.-h),539*h,col,'en',.5,g)
            a.line(1001,242,1001,242+451*h,col,1.87,g*.725)
            a.text('未解',1196,369,126,col,'display',.5,g,4.2)
            a.text('之题',1196,540,126,(.671,.183,.049),'display',.5,g,4.2)
            u=np.linspace(0,math.pi*2,121)
            for j in range(8):
                a.path(vec(1194+(121-8*j)*np.cos(u),672+19*np.sin(u*4.+j*.23+s)),col,1.05,g*.47)
            k=ease(158.417,158.782,s)*(1.-ease(158.95,159.195,s))
            m=ease(158.784,159.243,s)
            x=743+15*m;y=596+111*m
            a.flare(x,y,124,EM,k*.67)
            a.disc(x,y,31-24*m,(.949,.412,.157),k)
