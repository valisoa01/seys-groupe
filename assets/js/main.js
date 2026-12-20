/* SEYS GROUP — interactions partagées */
(function(){
  'use strict';
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasGsap = !!window.gsap;
  if (hasGsap) window.gsap.registerPlugin(window.ScrollTrigger);

  /* ---------- nav ---------- */
  const nav = document.querySelector('.nav');
  const onScroll = () => nav && nav.classList.toggle('scrolled', window.scrollY > 40);
  window.addEventListener('scroll', onScroll, {passive:true}); onScroll();

  const burger = document.querySelector('.burger');
  const menu = document.querySelector('.mobile-menu');
  if (burger && menu) {
    burger.addEventListener('click', () => {
      const open = menu.classList.toggle('open');
      burger.classList.toggle('open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    });
    menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      menu.classList.remove('open'); burger.classList.remove('open');
      document.body.style.overflow = '';
    }));
  }

  /* active link */
  const sections = [...document.querySelectorAll('section[id]')];
  const links = [...document.querySelectorAll('.nav-link')];
  if (sections.length && links.length) {
    const obs = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          links.forEach(l => l.classList.toggle('active', l.getAttribute('href') === '#' + e.target.id));
        }
      });
    }, {rootMargin:'-40% 0px -55% 0px'});
    sections.forEach(s => obs.observe(s));
  }

  /* ---------- animations au défilement ---------- */
  const revealEls = [...document.querySelectorAll('.reveal')];
  if (hasGsap && window.ScrollTrigger && !reduceMotion) {
    revealEls.forEach((el,i) => {
      window.gsap.fromTo(el, {y:34, opacity:0}, {
        y:0, opacity:1, duration:0.85, delay:(i%6)*0.07, ease:'power3.out',
        scrollTrigger:{trigger:el, start:'top 88%', once:true}
      });
    });
  } else {
    revealEls.forEach(el => { el.classList.add('is-in'); });
  }

  /* ---------- compteurs ---------- */
  const counters = [...document.querySelectorAll('[data-count]')];
  if (counters.length && !reduceMotion) {
    const fmt = (n) => n.toLocaleString('fr-FR');
    const run = (el) => {
      const target = parseFloat(el.dataset.count), dur = 1200, start = performance.now();
      const tick = (t) => {
        const p = Math.min((t-start)/dur, 1);
        const eased = 1 - Math.pow(1-p, 3);
        el.textContent = fmt(Math.round(target * eased));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    };
    if (hasGsap && window.ScrollTrigger) {
      counters.forEach(el => window.gsap.fromTo(el, {innerText:'0'}, {scrollTrigger:{trigger:el, start:'top 90%', once:true}, onStart:() => run(el)}));
    } else {
      const io = new IntersectionObserver((entries) => entries.forEach(e => { if(e.isIntersecting){ run(e.target); io.unobserve(e.target);} }), {threshold:.4});
      counters.forEach(el => io.observe(el));
    }
  } else {
    counters.forEach(el => el.textContent = el.dataset.count);
  }

  /* ---------- cartes 3D (tilt) ---------- */
  const tiltEls = [...document.querySelectorAll('.tilt')];
  if (tiltEls.length && !reduceMotion && matchMedia('(pointer:fine)').matches) {
    tiltEls.forEach(card => {
      const fine = card.querySelector('.tilt-inner') || card;
      card.addEventListener('mousemove', (ev) => {
        const r = card.getBoundingClientRect();
        const px = (ev.clientX - r.left) / r.width - .5;
        const py = (ev.clientY - r.top) / r.height - .5;
        card.style.transform = `perspective(950px) rotateY(${px*9}deg) rotateX(${-py*9}deg) translateY(-6px)`;
        fine.style.transform = `translateZ(60px)`;
      });
      card.addEventListener('mouseleave', () => {
        card.style.transform = '';
        fine.style.transform = '';
      });
    });
  }

  /* ---------- vague de particules hero (mouse parallax) ---------- */
  const hero = document.querySelector('.hero');
  if (hero && !reduceMotion && matchMedia('(pointer:fine)').matches) {
    hero.addEventListener('mousemove', (ev) => {
      const r = hero.getBoundingClientRect();
      const nx = (ev.clientX - r.left)/r.width - .5;
      const ny = (ev.clientY - r.top)/r.height - .5;
      hero.querySelectorAll('[data-depth]').forEach(el => {
        const d = parseFloat(el.dataset.depth) || .1;
        el.style.transform = `translate3d(${nx*d*140}px, ${ny*d*140}px, 0) translateY(${ny*d*30}px)`;
      });
    });
    hero.addEventListener('mouseleave', () => {
      hero.querySelectorAll('[data-depth]').forEach(el => el.style.transform = '');
    });
  }

  /* ---------- retour en haut ---------- */
  const backTop = document.getElementById('back-top');
  if (backTop) {
    window.addEventListener('scroll', () => backTop.classList.toggle('show', window.scrollY > 700), {passive:true});
    backTop.addEventListener('click', () => window.scrollTo({top:0, behavior: reduceMotion ? 'auto' : 'smooth'}));
  }

  /* ---------- toast ---------- */
  const toast = document.getElementById('toast');
  window.showToast = (msg, ok = true) => {
    if (!toast) return;
    toast.textContent = msg;
    toast.style.borderColor = ok ? 'rgba(24,197,120,.4)' : 'rgba(199,54,54,.45)';
    toast.style.color = ok ? '#0F2E4B' : '#7A2020';
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 3600);
  };

  /* ---------- formulaire ---------- */
  const form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', (ev) => {
      ev.preventDefault();
      const get = (id) => form.querySelector(id);
      const name = get('#cf-name'), phone = get('#cf-phone'), email = get('#cf-email'), msg = get('#cf-msg');
      let err = '';
      if (!name.value.trim()) err = 'Merci de renseigner votre nom.';
      else if (!phone.value.trim()) err = 'Merci de renseigner votre téléphone.';
      else if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value.trim())) err = 'Merci d’indiquer une adresse e-mail valide.';
      else if (!msg.value.trim() || msg.value.trim().length < 10) err = 'Votre message doit contenir au moins 10 caractères.';
      if (err) { window.showToast && window.showToast(err, false); return; }
      const sess = {name:name.value.trim(), phone:phone.value.trim(), email:email.value.trim(), entity:get('#cf-entity').value, msg:msg.value.trim(), at:new Date().toISOString()};
      try { localStorage.setItem('seys-contact-draft', JSON.stringify(sess)); } catch(e){}
      form.reset();
      window.showToast && window.showToast('Merci ! Votre demande a bien été envoyée. Nous revenons vers vous sous 24 h.');
    });
  }
    /* ---------- preloader + barre de progression + lueur curseur ---------- */
  const pre = document.getElementById('preloader');
  if (pre) {
    const fill = document.getElementById('pl-fill');
    let p = 0;
    const tick = setInterval(() => {
      p = Math.min(100, p + 8 + Math.random() * 14);
      if (fill) fill.style.width = p + '%';
      if (p >= 100) {
        clearInterval(tick);
        setTimeout(() => pre.classList.add('done'), 250);
      }
    }, 90);
  }
  const prog = document.getElementById('scroll-progress');
  if (prog) {
    const onProg = () => {
      const h = document.documentElement;
      prog.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight) * 100) + '%';
    };
    window.addEventListener('scroll', onProg, {passive:true}); onProg();
  }
  const glow = document.getElementById('cursor-glow');
  if (glow && !reduceMotion && matchMedia('(pointer:fine)').matches) {
    let gx = innerWidth/2, gy = innerHeight/2, tx = gx, ty = gy;
    addEventListener('mousemove', e => { tx = e.clientX; ty = e.clientY; }, {passive:true});
    (function loop(){
      gx += (tx - gx) * .08; gy += (ty - gy) * .08;
      glow.style.transform = `translate(${gx - 260}px, ${gy - 260}px)`;
      requestAnimationFrame(loop);
    })();
  }

  /* ---------- entrée cinématique du hero ---------- */
  if (hasGsap && !reduceMotion) {
    const tl = gsap.timeline({defaults:{ease:'power3.out'}});
    tl.fromTo('.nav', {y:-40, opacity:0}, {y:0, opacity:1, duration:.8}, .2)
      .fromTo('.hero .section-tag', {y:24, opacity:0}, {y:0, opacity:1, duration:.7}, .4)
      .fromTo('.hero h1', {y:60, opacity:0, filter:'blur(8px)'}, {y:0, opacity:1, filter:'blur(0px)', duration:1.1}, .55)
      .fromTo('.hero .section-lead', {y:30, opacity:0}, {y:0, opacity:1, duration:.8}, .8)
      .fromTo('.hero .btn-primary, .hero .btn-ghost', {y:24, opacity:0}, {y:0, opacity:1, stagger:.12, duration:.7}, .95)
      .fromTo('.hero-chip', {scale:.6, opacity:0}, {scale:1, opacity:1, stagger:.1, duration:.8, ease:'back.out(1.7)'}, 1);
  }

  /* ---------- parallax au scroll (GSAP ScrollTrigger) ---------- */
  if (hasGsap && !reduceMotion && window.ScrollTrigger) {
    gsap.utils.toArray('.hero-content').forEach(el => {
      gsap.to(el, {
        yPercent: 18, opacity: .25, ease: 'none',
        scrollTrigger: {trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true}
      });
    });
    gsap.utils.toArray('#entites .card-3d, #qui-sommes-nous .reveal').forEach((el, i) => {
      gsap.fromTo(el, {y: 60, opacity: 0}, {
        y: 0, opacity: 1, duration: .9, ease: 'power3.out', delay: (i % 5) * .08,
        scrollTrigger: {trigger: el, start: 'top 88%', once: true}
      });
    });
  }

  /* ---------- boutons magnétiques ---------- */
  if (!reduceMotion && matchMedia('(pointer:fine)').matches) {
    document.querySelectorAll('.btn-primary, .btn-ghost').forEach(btn => {
      btn.addEventListener('mousemove', e => {
        const r = btn.getBoundingClientRect();
        btn.style.transform = `translate(${(e.clientX-r.left-r.width/2)*.18}px, ${(e.clientY-r.top-r.height/2)*.3}px)`;
      });
      btn.addEventListener('mouseleave', () => btn.style.transform = '');
    });
  }
})();


