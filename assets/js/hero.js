/* SEYS GROUP — scène 3D d'accueil (WebGL) */
import * as THREE from 'three';

const canvas = document.getElementById('hero-canvas');
if (canvas && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let raf = null, visible = true, t = 0;

  try {
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 100);
    camera.position.set(0, 0, 11);

    const renderer = new THREE.WebGLRenderer({ canvas, antialias:true, alpha:true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

    /* lemniscate BF (figure en 8) */
    const pts = [];
    for (let i = 0; i < 220; i++) {
      const t = (i / 220) * Math.PI * 2;
      const s = Math.sin(t), c = Math.cos(t);
      const d = s*s + 1;
      pts.push(new THREE.Vector3((c / d) * 6.4, (s * c / d) * 6.4, 0));
    }
    const curve = new THREE.CatmullRomCurve3(pts);
    const tubeGeo = new THREE.TubeGeometry(curve, 300, 0.5, 12, true);
    const mat = new THREE.MeshStandardMaterial({
      color: 0x0CCBDA, emissive: 0x0CCBDA, emissiveIntensity: 0.35,
      metalness: 0.65, roughness: 0.28,
    });
    const loop = new THREE.Mesh(tubeGeo, mat);
    scene.add(loop);

    /* second anneau ambre, plus petit */
    const amberGeo = new THREE.TorusGeometry(2.35, 0.12, 10, 90);
    const amberMat = new THREE.MeshStandardMaterial({
      color: 0xF5B31B, emissive: 0xF5B31B, emissiveIntensity: 0.4, metalness: 0.6, roughness: 0.3,
    });
    const amber = new THREE.Mesh(amberGeo, amberMat);
    amber.scale.set(1, 1, 1); amber.position.z = -0.2; amber.rotation.x = Math.PI / 2.6;
    scene.add(amber);

    /* particules flottantes */
    const particles = [];
    const colors = [0x9CFDFD, 0xF5B31B, 0x1E5FA8, 0x0CCBDA];
    const pGeo = new THREE.IcosahedronGeometry(0.16, 0);
    for (let i = 0; i < 26; i++) {
      const m = new THREE.MeshStandardMaterial({ color: colors[i % 4], emissive: colors[i % 4], emissiveIntensity: 0.5, roughness: 0.4, metalness: 0.3 });
      const p = new THREE.Mesh(pGeo, m);
      const a = Math.random() * Math.PI * 2, r = 3.4 + Math.random() * 4.4;
      p.position.set(Math.cos(a) * r, (Math.random() - 0.5) * 4.4, (Math.random() - 0.5) * 2.4);
      p.userData = { speed: 0.3 + Math.random() * 0.6, phase: Math.random() * Math.PI * 2, spin: 0.4 + Math.random() * 1.4 };
      particles.push(p); scene.add(p);
    }

    /* lumières */
    scene.add(new THREE.AmbientLight(0xffffff, 0.55));
    const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(4, 6, 8); scene.add(key);
    const cyan = new THREE.PointLight(0x0CCBDA, 12, 24); cyan.position.set(-6, 2, 5); scene.add(cyan);
    const amberL = new THREE.PointLight(0xF5B31B, 8, 20); amberL.position.set(6, -3, 4); scene.add(amberL);

    const setSize = () => {
      const w = canvas.clientWidth || canvas.parentElement.clientWidth;
      const h = canvas.clientHeight || canvas.parentElement.clientHeight;
      renderer.setSize(w, h, false);
      camera.aspect = w / h; camera.updateProjectionMatrix();
    };
    const ro = new ResizeObserver(setSize); ro.observe(canvas); setSize();

    const render = () => {
      if (!visible) { raf = null; return; }
      t += 0.016;
      loop.rotation.y = t * 0.35; loop.rotation.x = Math.sin(t * 0.22) * 0.4;
      amber.rotation.z = t * 0.7; amber.rotation.x = Math.PI / 2.6 + Math.sin(t * 0.6) * 0.18;
      particles.forEach(p => {
        p.position.y = Math.sin(t * p.userData.speed + p.userData.phase) * 0.7;
        p.rotation.x += 0.02 * p.userData.spin; p.rotation.y += 0.02 * p.userData.spin;
      });
      renderer.render(scene, camera);
      raf = requestAnimationFrame(render);
    };
    const start = () => { if (raf === null) raf = requestAnimationFrame(render); };
    const stop = () => { visible = false; if (raf !== null) { cancelAnimationFrame(raf); raf = null; } };
    const startLoop = () => { visible = true; start(); };
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => e.isIntersecting ? startLoop() : stop());
    });
    io.observe(canvas); startLoop();
  } catch (err) {
    canvas.style.display = 'none';
  }
} else if (canvas) {
  canvas.style.display = 'none';
}
