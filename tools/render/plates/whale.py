"""Two spot colours cut from the original 2304² whale artwork.

The outer profile, the white eye and the belly all follow the same signed
distance field as the wave reflection. Neither ink takes an environment map.
"""
from functools import lru_cache
import cv2
import numpy as np
from scenes.tide import artwork,distance

BLUE=tuple(v/255 for v in bytes.fromhex('4d6bfe'))

@lru_cache(maxsize=1)
def separation():
    blue=distance()
    mask=(artwork('deepseek')>127).astype('uint8')
    # Isolate negative space enclosed by the outline. Pad before flooding
    # since the source touches the left and right sides of its square.
    blank=np.pad(mask,1)
    cv2.floodFill(blank,None,(0,0),2)
    silhouette=(blank[1:-1,1:-1]!=2).astype('uint8')
    d=cv2.distanceTransform(silhouette,cv2.DIST_L2,5)-cv2.distanceTransform(1-silhouette,cv2.DIST_L2,5)
    cover=(d-.5*np.sign(d))/len(d)
    return np.dstack([blue,cover]).astype('f2')


PLANE=r'''
float silhouette(vec2 xy){
    vec2 q=rot(-crestPose.w)*(xy-crestPose.xy)/crestPose.z;
    float contour=textureLod(whaleField,q+.5,0.).g;
    return min(contour,.5-max(abs(q.x),abs(q.y)))*crestPose.z;
}
vec3 flatInk(vec2 xy,vec3 scene,float hull,float sep){
    float outer=silhouette(xy);
    float cover=S(-.58,.58,outer)*(1.-S(-2.23,1.78,sep));
    vec3 blue=vec3(DEEPSEEK_RGB);
    vec3 white=vec3(1.);
    float stroke=S(-.57,.57,hull);
    // At the silhouette's outer edge there is only one coverage term.
    // The interior white never makes a pale fringe on the blue.
    vec3 logo=mix(white,blue,max(stroke,1.-S(.6,1.51,outer)));
    return mix(scene,logo,cover*ramp(112.893,113.408,T));
}
'''.replace('DEEPSEEK_RGB',','.join(str(v) for v in BLUE))


class Whale:
    def program(self,k):
        node=super().program(k)
        if not getattr(node,'separated',False):
            data=separation()
            field=self.ctx.texture(data.shape[:2],2,data.tobytes(),dtype='f2')
            field.repeat_x=field.repeat_y=False
            node.field.release()
            node.field=field
            node.separated=True
        return node

    def material(self,k):
        s=super().material(k)
        # The unpadded square is tangent to the tail and nose. Clip there
        # instead of continuing the edge texel into two visible spikes.
        s=s.replace('(textureLod(whaleField,p+.5,0.).r-length(max(abs(p)-.5,0.)))',
                    'min(textureLod(whaleField,p+.5,0.).r,.5-max(abs(p.x),abs(p.y)))')
        # Replace the old casting at the artwork boundary, before foam,
        # droplets and occlusion are evaluated in front of the mark.
        s=s[:s.index('vec3 swRelief(')]+PLANE+s[s.index('vec3 marine('):]
        a=s.index('    if(sep<2.9&&hull>-41.)')
        b=s.index('        float spray=fb(xy',a)
        c=s.index('    float focus=gauss(xy.x-crestPose.x,535.)')
        d=s.index('    vec3 l=mix(prev,c,iris);')
        return (s[:a]+s[c:d]+'''
    // The reflected light belongs to the seascape, never to the artwork.
    float brightness=dot(c,vec3(.276,.62,.104));
    c=mix(brightness*vec3(1.144,1.003,.857),c,S(.004,.08,c.r-c.b));
    if(sep<2.9){
        c=flatInk(xy,c,hull,sep);
        c+=moon*.183*gauss(hull,19.47)*gauss(sep,22.)*breakTime;
'''+s[b:c]+s[d:])
