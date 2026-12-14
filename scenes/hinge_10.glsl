// The closed book's inner brass hinge becomes the edge of the next dial.
// p is the same centred picture-space coordinate in both lenses.
vec3 hinge_10(vec2 p){
    vec2 u=vec2(abs(p.x)*1080.-421.,p.y*1080.+47.);
    float d=rounded(u,vec2(411.,389.),6.);
    float gleam=gauss(p.x,.123);
    float wash=gauss(p.x-.286+p.y*.27,.376)*gauss(p.y+.061,.542);
    float light=gauss(p.x+.342+p.y*.36,.152);
    float leaf=S(-.001,.001,p.x);
    float grain=fb((u+vec2(183.,0.)*leaf)*.008)+.237*noise(u*.331);
    vec3 c=vec3(.027,.021,.016)+bronze*.067*wash;
    vec3 leather=vec3(.109,.074,.051)+bronze*(.09*grain+.044*light);
    vec3 parchment=vec3(.162,.128,.091)+bronze*(.116*grain+.084*wash);
    vec3 leaves=mix(leather,parchment,leaf);
    leaves*=1.-.51*gauss(p.x,.033);
    leaves+=bronze*(.207*gauss(d+21.,1.14)+.089*gauss(d+26.,.82));
    c=mix(c,leaves,1.-S(-.93,.92,d));
    c+=bronze*(.131*gauss(d,1.2)+.07*gauss(d-10.,3.1)+.122*gleam);
    c+=bronze*(gauss(p.x,.0013)+.192*gauss(p.x,.012))*(1.-S(.271,.363,p.y));
    return c;
}
