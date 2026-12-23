from revisar import viewer,here
from pathlib import Path
import sys,json
def verify(p):
    result=p.evaluate("""()=>{
      const svg=rig.svg, root=rig.node('fixie_root'),bounds={},issues=[];
      let count=0;
      for(const code of [...Object.keys(DATA.poses),...Object.keys(ACTIONS)]){
        let minX=Infinity,maxX=-Infinity,minY=Infinity,maxY=-Infinity;
        const pose=code.startsWith("P"),steps=pose?1:Math.round(ACTIONS[code].seconds*30);
        for(let i=0;i<steps;i++){
          if(pose)rig.setPose(code);else rig.renderAt(code,i/30);
          const inv=svg.getScreenCTM().inverse();
          const draw=root.querySelectorAll('path,rect,circle');
          for(const el of draw){
            const b=el.getBBox(),m=inv.multiply(el.getScreenCTM());
            for(const x of [b.x,b.x+b.width])for(const y of [b.y,b.y+b.height]){
              const u=m.a*x+m.c*y+m.e,v=m.b*x+m.d*y+m.f;
              minX=Math.min(minX,u);maxX=Math.max(maxX,u);minY=Math.min(minY,v);maxY=Math.max(maxY,v);
            }
          }
          count++;
        }
        bounds[code]=[minX,minY,maxX,maxY].map(Math.round);
        if(minX< -95||maxX>1375||minY< -92||maxY>1752)issues.push([code,bounds[code]]);
      }
      return {count,bounds,issues};
    }""")
    print(result['count'],result['issues'],flush=True)
    for id in ['D05','D19','D23']:
        p.evaluate("id=>FIXIE.renderAt(id,.8)",id)
        a=p.evaluate("FIXIE.getSvg()")
        p.evaluate("FIXIE.setPose('P17')")
        p.evaluate("id=>FIXIE.renderAt(id,.8)",id)
        assert a==p.evaluate("FIXIE.getSvg()"),id
    p.evaluate("FIXIE.setPose('P05')")
    p.click('#compare')
    p.set_viewport_size({'width':390,'height':844})
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    p.select_option('#clip','D14')
    p.click('#play')
    p.wait_for_timeout(300)
    assert p.evaluate('rig.time>0')
    p.click('#play')
    assert not p.evaluate('rig.playing')
    return result
if __name__=='__main__':
 with viewer() as p:
    r=verify(p)
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(r,indent=2))
    assert not r['issues']
