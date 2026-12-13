(() => {
  const viewer = document.querySelector('#crystal');
  const canvas = viewer.querySelector('canvas');
  const ctx = canvas.getContext('2d');
  if (!ctx) return;

  // Integer coordinates in quarters of a conventional cubic cell. Diamond
  // consists of two FCC sublattices offset by (1,1,1) in these units.
  const fcc = [[0,0,0], [0,2,2], [2,0,2], [2,2,0]];
  const models = {
    fcc: { name: 'Face-centred cubic', basis: fcc, radius2: 16 },
    bcc: { name: 'Body-centred cubic', basis: [[0,0,0], [2,2,2]], radius2: 16 },
    diamond: { name: 'Diamond cubic', basis: [...fcc, ...fcc.map(p => p.map(x => x + 1))], radius2: 11 }
  };
  function lattice({basis, radius2}) {
    const points = [];
    const norm2 = ([x,y,z]) => x*x + y*y + z*z;
    for (const [a,b,c] of basis) {
      for (const x of [-4,0,4]) for (const y of [-4,0,4]) for (const z of [-4,0,4]) {
        const p = [x+a, y+b, z+c];
        if (norm2(p) <= radius2) points.push(p);
      }
    }
    points.sort((a,b) => norm2(a) - norm2(b));
    const nearest2 = norm2(points[1]);
    const edges = [];
    const neighbours = points.map(() => new Set());
    points.forEach((p, i) => {
      for (let j = 0; j < i; j++) {
        if (norm2(p.map((x,k) => x - points[j][k])) !== nearest2) continue;
        neighbours[i].add(j);
        neighbours[j].add(i);
        edges.push([i,j]);
      }
    });
    return {points, edges, neighbours, scale: 179 / Math.sqrt(radius2)};
  }

  const spin = viewer.querySelector('#spin');
  const options = viewer.querySelectorAll('[data-model]');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const width = 560, height = 420;
  let model, projected, yaw, pitch, hover = -1, drag = null;
  let tiltX = 0, tiltY = 0, playing = false, visible = true, frame = 0, last = 0;
  const cruise = 0.00014; // radians per millisecond
  let direction = 1, coastX = 0, coastY = 0;

  function draw() {
    const a = yaw + tiltX, b = pitch + tiltY;
    const ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
    function rotate([x,y,z]) {
      const depth = z*ca - x*sa;
      return [x*ca + z*sa, y*cb - depth*sb, y*sb + depth*cb];
    }
    projected = model.points.map((p,i) => {
      const [x,y,z] = rotate(p).map(v => v * model.scale);
      return {i, x:width/2+x, y:height/2-y, z};
    });
    ctx.clearRect(0, 0, width, height);
    ctx.beginPath();
    ctx.ellipse(280, 210, 241, 178, -0.31, 0, 2*Math.PI);
    ctx.setLineDash([3,7]);
    ctx.lineWidth = 1;
    ctx.strokeStyle = '#b6cbbb';
    ctx.stroke();
    ctx.setLineDash([]);

    // Paint the wireframe first so a link never runs across an atom.
    const selected = hover < 0 ? 0 : hover;
    for (const [i,j] of model.edges) {
      const active = i === selected || j === selected;
      const from = projected[i], to = projected[j];
      const depth = ((from.z + to.z)/2 + 179)/358;
      ctx.strokeStyle = active ? '#36795e' : '#769988';
      ctx.lineWidth = active ? 2.3 : 1.5;
      ctx.globalAlpha = hover >= 0 && !active ? 0.14 : 0.34 + depth*0.56;
      ctx.beginPath();
      ctx.moveTo(from.x, from.y);
      ctx.lineTo(to.x, to.y);
      ctx.stroke();
    }
    for (const {i,x,y,z} of [...projected].sort((p,q) => p.z-q.z)) {
      const depth = (z+179)/358;
      const focus = i === selected, near = model.neighbours[selected].has(i);
      const r = focus ? 17 : (near ? 12 : 9) + depth*4;
      const colors = focus ? ['#ffe2bd','#d17a45','#8b421e'] :
        near ? ['#a5ddbe','#348467','#114d39'] : ['#eff6eb','#a6c0ad','#628675'];
      ctx.globalAlpha = hover >= 0 && !near && !focus ? 0.25 : 0.83 + depth*0.17;
      const shade = ctx.createRadialGradient(x-r*.35,y-r*.4,0,x,y,r);
      shade.addColorStop(0, colors[0]);
      shade.addColorStop(.62, colors[1]);
      shade.addColorStop(1, colors[2]);
      ctx.fillStyle = shade;
      ctx.beginPath();
      ctx.arc(x,y,r,0,2*Math.PI);
      ctx.fill();
      ctx.lineWidth = 1.6;
      ctx.strokeStyle = '#fafaf7';
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
    // Small orientation triad in the same frame as the atoms.
    ctx.strokeStyle = ctx.fillStyle = '#416957';
    ctx.font = 'italic 17px Georgia, serif';
    ctx.textAlign = 'center';
    ctx.lineWidth = 1.4;
    [[1,0,0],[0,1,0],[0,0,1]].forEach((axis,i) => {
      const [x,y] = rotate(axis);
      ctx.beginPath();
      ctx.moveTo(55,363);
      ctx.lineTo(55+32*x,363-32*y);
      ctx.stroke();
      if (Math.hypot(x,y) > .35) ctx.fillText('xyz'[i],55+46*x,369-46*y);
    });
  }

  function tick(time) {
    if (time-last >= 32) {
      if (last) {
        const dt = Math.min(time-last, 75);
        const decay = Math.exp(-dt/350);
        yaw += direction*cruise*dt + coastX*350*(1-decay);
        pitch += coastY*350*(1-decay);
        coastX *= decay;
        coastY *= decay;
      }
      last = time;
      draw();
    }
    frame = requestAnimationFrame(tick);
  }
  function schedule() {
    cancelAnimationFrame(frame);
    last = 0;
    if (playing && visible && !document.hidden && hover < 0 && !drag) {
      frame = requestAnimationFrame(tick);
    }
  }
  function play(value) {
    playing = value;
    if (!value) coastX = coastY = 0;
    spin.classList.toggle('paused', !playing);
    spin.title = playing ? 'Pause rotation' : 'Start rotation';
    spin.setAttribute('aria-label', spin.title);
    schedule();
  }
  function reset() {
    direction = 1;
    coastX = coastY = 0;
    yaw = 0.63;
    pitch = 0.25;
    tiltX = tiltY = 0;
    hover = -1;
    draw();
    schedule();
  }
  function select(key) {
    model = lattice(models[key]);
    options.forEach(button => button.setAttribute('aria-pressed', button.dataset.model === key));
    viewer.querySelector('strong').textContent = models[key].name;
    viewer.querySelector('p').textContent = 'Bulk coordination number · ' + model.neighbours[0].size;
    reset();
  }
  function hit(event) {
    const box = canvas.getBoundingClientRect();
    const x = (event.clientX-box.left)*width/box.width;
    const y = (event.clientY-box.top)*height/box.height;
    const radius = event.pointerType === 'touch' ? 28 : 17;
    let found = -1;
    for (const p of projected) {
      if (Math.hypot(x-p.x,y-p.y) <= radius && (found < 0 || p.z > projected[found].z)) found = p.i;
    }
    return found;
  }
  canvas.addEventListener('pointerdown', e => {
    if (!e.isPrimary || e.button !== 0) return;
    canvas.setPointerCapture(e.pointerId);
    drag = {id:e.pointerId, x:e.clientX, y:e.clientY, yaw:yaw+tiltX, pitch:pitch+tiltY,
      moved:false, time:e.timeStamp, vx:0, vy:0};
    schedule();
  });
  canvas.addEventListener('pointermove', e => {
    if (!e.isPrimary) return;
    if (drag) {
      if (e.pointerId !== drag.id) return;
      const dx = e.clientX-drag.x, dy = e.clientY-drag.y;
      if (!drag.moved && Math.hypot(dx,dy) < 4) return;
      const dt = Math.max(8, e.timeStamp-drag.time);
      const nextYaw = drag.yaw + dx*4/canvas.clientWidth;
      const nextPitch = drag.pitch + dy*4/canvas.clientWidth;
      drag.vx = (nextYaw - yaw - tiltX)/dt;
      drag.vy = (nextPitch - pitch - tiltY)/dt;
      drag.time = e.timeStamp;
      drag.moved = true;
      hover = -1;
      tiltX = tiltY = 0;
      yaw = nextYaw;
      pitch = nextPitch;
    } else if (e.pointerType === 'mouse') {
      const previous = hover;
      hover = hit(e);
      if (playing && !motion.matches && hover < 0) {
        tiltX = (e.offsetX/canvas.clientWidth-.5)*.18;
        tiltY = (e.offsetY/canvas.clientHeight-.5)*.18;
      }
      if (previous !== hover) schedule();
    }
    draw();
  });
  canvas.addEventListener('pointerup', e => {
    if (!drag || e.pointerId !== drag.id) return;
    if (!drag.moved) {
      const atom = hit(e);
      hover = e.pointerType === 'touch' && hover === atom ? -1 : atom;
    } else if (playing) {
      // Resume the slow spin after a hold, or ease out of a flick.
      const {vx,vy,time} = drag;
      if (Math.abs(vx) > cruise) direction = Math.sign(vx);
      const speed = Math.hypot(vx,vy);
      const freshness = Math.max(0, 1 - (e.timeStamp-time)/120);
      const gain = freshness * 0.003 / Math.max(speed, 0.003);
      coastX = (vx - direction*cruise)*gain;
      coastY = vy*gain;
    }
    drag = null;
    draw();
    schedule();
  });
  canvas.addEventListener('lostpointercapture', e => {
    if (drag && drag.id === e.pointerId) {
      drag = null;
      schedule();
    }
  });
  canvas.addEventListener('pointerleave', e => {
    if (drag || e.pointerType !== 'mouse') return;
    hover = -1;
    tiltX = tiltY = 0;
    draw();
    schedule();
  });
  canvas.addEventListener('keydown', e => {
    const directions = {ArrowLeft:[-1,0], ArrowRight:[1,0], ArrowUp:[0,-1], ArrowDown:[0,1]};
    if (e.key === 'Home') { e.preventDefault(); reset(); return; }
    if (!Object.hasOwn(directions, e.key)) return;
    e.preventDefault();
    play(false);
    hover = -1;
    const [dx,dy] = directions[e.key];
    yaw += dx*.15;
    pitch += dy*.15;
    draw();
  });
  spin.addEventListener('click', () => { hover = -1; draw(); play(!playing); });
  options.forEach(button => button.addEventListener('click', () => select(button.dataset.model)));
  motion.addEventListener('change', () => { if (motion.matches) play(false); });
  document.addEventListener('visibilitychange', schedule);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); }).observe(canvas);
  }
  function resize() {
    const ratio = Math.min(3, devicePixelRatio || 1);
    canvas.width = Math.round(canvas.clientWidth*ratio);
    canvas.height = Math.round(canvas.width*height/width);
    ctx.setTransform(canvas.width/width,0,0,canvas.height/height,0,0);
    draw();
  }
  select('fcc');
  document.querySelector('#static-lattice').hidden = true;
  viewer.hidden = false;
  resize();
  new ResizeObserver(resize).observe(canvas);
  play(!motion.matches);
})();
