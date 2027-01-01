// Thin-Pod logger PCB Rev A | Pico 2 W retainer C | millimetres
// +Y towards USB. In the assembly +X is the C1 side, pin 1 at upper left.
// The print parts turn over about Y. Print exactly as exported, pocket UP.
// Select only frame, coupon or shim for printing. Print two loose shims.
part="frame"; // [frame,coupon,shim,reference,loaded,analysis,plan_free,plan_open]
body_width=2.54; // [2.45:0.01:2.62]
body_length=51.18; // [50.8:0.01:51.48]
body_height=8.50; // [8.4:0.05:8.8]
preload=0.75; // [0.45:0.05:0.75]
/* [Hidden] */
$fn=96;
spacing=17.78;
pitch=2.54;
thick=6.80;
recess=0.80;
roof=1.80;
pocket_half=2.50;
pocket_r=1.20;
cy=1.27;
opened=preload;
d=(spacing-body_width)/2;
o=d+body_width;
t=body_length/2;
rib=d-2.40;
tip=-14;
cap=t+1.76;
usb=26.40;
assert(body_width>=2.45 && body_width<=2.62);
assert(body_length>=50.8 && body_length<=51.48);
assert(body_height>=8.4 && body_height<=8.8);
assert(preload>=.45 && preload<=.75);
assert(body_height-recess-roof>=5.6);
echo("Board gap",body_height-recess-thick,"Pocket soffit",body_height-recess-roof);
echo("Free throat",body_width-preload,"Inner faces",2*d);
module rounded(r){offset(r=r)offset(delta=-r)children();}
function flex(y,u)=let(a=max(0,(t-y)/(t+10.4))) u*(a<1 ? a*a*(3-a)/2 : 1+1.5*(a-1));
// Both arms use the A contact land. The C1 side gains a wide local rib.
module jaw(u=0,right=true){
 function df(y)=flex(y,u);
 w=right ? 1.0:0;
 difference(){
  rounded(.55) difference(){
  rounded(.5)polygon([
    [rib,tip],[12.22+df(tip),tip],[12.44+df(-10.4),-10.4],
    [12.60+df(-8),-8],[13.10+w+df(-3),-3],[13.60+w+df(5.5),5.5],
    [14.10+df(12),12],[14.30+df(18.5),18.5],
    [13.28,cap],[rib,cap]
  ]);
  // Clearance for the H1 fixing, extra material on the C1 side to offset pocket flex.
  translate([16.39,23.03])circle(r=right ? 4.03:4.205);
  }
  // USB stops, housing guides and the long cantilever contact land.
  rounded(.22)polygon([
   [d,tip-2],[d,t-3.2],[d-.23,t-1.90],[d-.23,t],
   [o+.23,t],[o+.23,t-1.90],[o+.16+df(t-4),t-4],
   [o+.23+df(13),13],[o+.16+df(5),5],[o+.01+df(-2),-2],
   [o-.07+df(-7),-7],[o-preload+df(-10.40),-10.40],
   [o-preload+df(-11.35),-11.35],[o+.58+df(tip),tip],
   [o+.58+df(tip),tip-2]
  ]);
 }
}
module plan(u=0,single=false){
 difference(){
  union(){
   jaw(u,true);
   if(!single){
    mirror([1,0,0])jaw(u,false);
    translate([-rib-.90,-13.75])square([2*rib+1.8,cap+13.75]);
   }
  }
  polygon([[-7.28,cap],[-6.30,usb],[6.30,usb],[7.28,cap],[7.28,30],[-7.28,30]]);
  if(!single){
   translate([0,5.25])rounded(1.8)square([2*rib,29.9],center=true);
   translate([0,usb])circle(r=1.55);
   translate([-5.12,23.52])circle(r=.96);
  }
 }
}
// Cut from the board side. Both transitions have a true radius in YZ.
// The flat top of the socket frame rests on the bed, without bridging.
module relief(){
 R=pocket_r;
 pts=concat([for(a=[180:5:270]) [cy-pocket_half+R*cos(a),roof+R+R*sin(a)]],
            [for(a=[270:5:360]) [cy+pocket_half+R*cos(a),roof+R+R*sin(a)]],
            [[cy+pocket_half+R,thick+2],[cy-pocket_half-R,thick+2]]);
 multmatrix([[0,0,1,8.6],[1,0,0,0],[0,1,0,0],[0,0,0,1]])
   linear_extrude(height=10)polygon(pts);
}
module frame(u=0,single=false){
 difference(){
  linear_extrude(height=thick,convexity=10)plan(u,single);
  relief();
 }
}
module installed(){
 translate([0,0,body_height-recess])mirror([0,0,1])frame(opened);
}
module strip(){
 color("#252e35")difference(){
  translate([-body_width/2,-t,0])cube([body_width,body_length,body_height]);
  for(i=[0:19])translate([0,pitch*(i-9.5),body_height-1.45])cube([1.02,1.02,3.1],center=true);
 }
 color("#ddb452")for(i=[0:19])translate([0,pitch*(i-9.5),-1.6])cube([.43,.60,3.2],center=true);
}
if(part=="frame")mirror([1,0,0])frame();
else if(part=="coupon")mirror([1,0,0])translate([-rib,0,0])frame(0,true);
else if(part=="shim")cube([8,2.8,recess]);
else if(part=="reference"){
 color("#228586")installed();
 for(x=[-spacing/2,spacing/2]) translate([x,0,0])strip();
 %color("#fa6743")translate([-7,-25.5,0])cube([14,9,10.6]);
 %color("#ffac29")translate([11.86,.02,0])cube([5,2.50,5.10]);
 %color("#d58a83")translate([-16.39,23.03,0])cylinder(r=3.45,h=7);
}
else if(part=="analysis")frame();
else if(part=="loaded")frame(opened);
else if(part=="plan_free")linear_extrude(thick)plan();
else if(part=="plan_open")linear_extrude(thick)plan(opened);
else assert(false,"Unknown part");
