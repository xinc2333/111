// Keep the register of the four sheets until each has unfolded. The
// compiler wall then tips towards the lens about its common optical axis.
float bank10=mc3(169.67,170.47,T);
float final10=mc3(170.86,171.53,T);
vec2 tilt10=vec2(.00017,-.00013)*bank10;
float angle10=.008-.027*team+.014*coast+.047*bank10;
vec2 q=rot(angle10)*(xy-center);
q/=max(.36,1.+dot(q,tilt10)+q.x*.000021*(.43+team))*(1.-.056*away);
