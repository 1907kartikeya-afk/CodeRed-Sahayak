// ============================================================
// Sahayak — WebGL 3D Atmosphere + State Directory & Live Calculator
// Inspired by byholm.co · Atmospheric, Tactile & Human
// ============================================================

document.addEventListener("DOMContentLoaded", () => {
  initThreeScene();
  initRegister();
  initCalculatorPreview();
  initModal();
});

// ------------------------------------------------------------
// 1. Three.js Smoked-Glass 3D Scene (Inspired by byholm.co)
// ------------------------------------------------------------
function initThreeScene() {
  const container = document.getElementById("three-canvas-container");
  if (!container || typeof THREE === "undefined") return;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(
    38,
    window.innerWidth / window.innerHeight,
    0.1,
    100
  );
  camera.position.set(0, 0, 5.8);

  const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.1;
  container.appendChild(renderer.domElement);

  // Group for mouse & scroll tilt
  const worldGroup = new THREE.Group();
  scene.add(worldGroup);

  // Smoked glass monolith / seal geometry
  const geometry = new THREE.BoxGeometry(2.4, 3.4, 0.22);
  
  // Smoked obsidian glass material
  const glassMaterial = new THREE.MeshPhysicalMaterial({
    color: 0x1a212d,
    emissive: 0x05070a,
    roughness: 0.15,
    metalness: 0.1,
    transmission: 0.65,
    ior: 1.52,
    reflectivity: 0.8,
    clearcoat: 0.9,
    clearcoatRoughness: 0.1,
    transparent: true,
    opacity: 0.85,
  });

  const mesh = new THREE.Mesh(geometry, glassMaterial);
  mesh.rotation.x = 0.2;
  mesh.rotation.y = -0.35;
  worldGroup.add(mesh);

  // Delicate inner gold emblem wireframe
  const innerGeo = new THREE.IcosahedronGeometry(0.85, 1);
  const wireMat = new THREE.MeshBasicMaterial({
    color: 0xd4b483,
    wireframe: true,
    transparent: true,
    opacity: 0.22,
  });
  const innerMesh = new THREE.Mesh(innerGeo, wireMat);
  mesh.add(innerMesh);

  // Ambient floating dust particles
  const particleCount = 180;
  const particleGeo = new THREE.BufferGeometry();
  const particlePositions = new Float32Array(particleCount * 3);

  for (let i = 0; i < particleCount * 3; i += 3) {
    particlePositions[i] = (Math.random() - 0.5) * 16;
    particlePositions[i + 1] = (Math.random() - 0.5) * 16;
    particlePositions[i + 2] = (Math.random() - 0.5) * 8;
  }
  particleGeo.setAttribute("position", new THREE.BufferAttribute(particlePositions, 3));

  const particleMat = new THREE.PointsMaterial({
    color: 0xc8aa7a,
    size: 0.045,
    transparent: true,
    opacity: 0.45,
  });
  const particles = new THREE.Points(particleGeo, particleMat);
  worldGroup.add(particles);

  // Lighting
  const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
  scene.add(ambientLight);

  const keyLight = new THREE.DirectionalLight(0xd4b483, 2.2);
  keyLight.position.set(4, 5, 4);
  scene.add(keyLight);

  const rimLight = new THREE.DirectionalLight(0x67e8f9, 1.4);
  rimLight.position.set(-4, -2, -3);
  scene.add(rimLight);

  // Mouse interactivity
  let mouseX = 0;
  let mouseY = 0;
  let targetX = 0;
  let targetY = 0;

  window.addEventListener("mousemove", (e) => {
    mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
    mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
  });

  // Resize handler
  window.addEventListener("resize", () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
  });

  // Animation Loop
  let clock = new THREE.Clock();
  function animate() {
    requestAnimationFrame(animate);
    const elapsedTime = clock.getElapsedTime();

    targetX += (mouseX * 0.35 - targetX) * 0.05;
    targetY += (mouseY * 0.35 - targetY) * 0.05;

    // Organic floating rotation
    mesh.rotation.y = -0.35 + Math.sin(elapsedTime * 0.4) * 0.15 + targetX;
    mesh.rotation.x = 0.2 + Math.cos(elapsedTime * 0.3) * 0.08 - targetY;
    mesh.position.y = Math.sin(elapsedTime * 0.6) * 0.12;

    innerMesh.rotation.y += 0.003;
    innerMesh.rotation.x += 0.002;

    particles.rotation.y = elapsedTime * 0.015;

    // Scroll depth effect
    const scrollY = window.scrollY || window.pageYOffset;
    worldGroup.position.y = scrollY * 0.0018;

    renderer.render(scene, camera);
  }
  animate();
}

// ------------------------------------------------------------
// 2. State & Union Territory Register (All 36 Jurisdictions)
// ------------------------------------------------------------
let currentStatesData = typeof ALL_STATES_AND_UTS !== "undefined" ? ALL_STATES_AND_UTS : [];

function initRegister() {
  const grid = document.getElementById("state-grid");
  const countEl = document.getElementById("state-count");
  const searchInput = document.getElementById("state-search-input");
  if (!grid) return;

  function renderStates(list) {
    grid.innerHTML = "";
    if (countEl) countEl.textContent = `${list.length} jurisdictions active`;

    if (list.length === 0) {
      grid.innerHTML = `<div style="grid-column:1/-1; padding:40px; text-align:center; color:var(--ink-secondary);">No state matching your query.</div>`;
      return;
    }

    list.forEach((item, index) => {
      const card = document.createElement("div");
      card.className = "state-card";
      card.setAttribute("role", "button");
      card.setAttribute("tabindex", "0");
      card.dataset.slug = item.slug;

      const numStr = String(index + 1).padStart(2, "0");
      const isUT = item.type === "UT";

      card.innerHTML = `
        <div>
          <div class="state-card__top">
            <span class="state-card__num">${numStr}</span>
            <span class="state-card__type">${isUT ? "UNION TERRITORY" : "STATE"}</span>
          </div>
          <h3 class="state-card__name">${item.name}</h3>
          <p class="state-card__native">${item.native_name || item.name}</p>
        </div>
        <div class="state-card__lang">
          <span>🗣️ ${item.primary_language}</span>
          <span class="state-card__arrow">→</span>
        </div>
      `;

      card.addEventListener("click", () => openLanguageModal(item));
      card.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          openLanguageModal(item);
        }
      });

      grid.appendChild(card);
    });
  }

  // Initial render
  renderStates(currentStatesData);

  // Search Filter
  if (searchInput) {
    searchInput.addEventListener("input", (e) => {
      const q = e.target.value.toLowerCase().trim();
      const filtered = currentStatesData.filter(s => 
        s.name.toLowerCase().includes(q) ||
        (s.native_name && s.native_name.toLowerCase().includes(q)) ||
        s.primary_language.toLowerCase().includes(q)
      );
      renderStates(filtered);
    });
  }

  // Attempt to fetch any fresh metadata from backend
  if (typeof API_BASE_URL === "string" && API_BASE_URL) {
    fetch(`${API_BASE_URL}/states`)
      .then(res => res.json())
      .then(data => {
        if (Array.isArray(data) && data.length > 0) {
          // Merge backend metadata
          currentStatesData = data;
          renderStates(currentStatesData);
        }
      })
      .catch(() => {
        // Local list in languages.js already rendered cleanly
      });
  }
}

// ------------------------------------------------------------
// 3. Language Selection Modal
// ------------------------------------------------------------
function initModal() {
  const modal = document.getElementById("lang-modal");
  const closeBtn = document.getElementById("close-modal-btn");
  if (!modal) return;

  if (closeBtn) {
    closeBtn.addEventListener("click", () => {
      modal.classList.remove("is-open");
    });
  }

  modal.addEventListener("click", (e) => {
    if (e.target === modal) {
      modal.classList.remove("is-open");
    }
  });

  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && modal.classList.contains("is-open")) {
      modal.classList.remove("is-open");
    }
  });
}

function openLanguageModal(state) {
  const modal = document.getElementById("lang-modal");
  const stateTitle = document.getElementById("modal-state-name");
  const nativeTitle = document.getElementById("modal-native-name");
  const optionsGrid = document.getElementById("modal-lang-options");
  if (!modal || !stateTitle || !optionsGrid) return;

  stateTitle.textContent = state.name;
  nativeTitle.textContent = state.native_name || "";

  // Get state languages
  const langs = typeof getLanguagesForState === "function"
    ? getLanguagesForState(state.slug, state.primary_language)
    : [state.primary_language || "Hindi", "English"];

  optionsGrid.innerHTML = "";
  langs.forEach(lang => {
    const btn = document.createElement("a");
    btn.className = "lang-btn";
    btn.href = `state.html?state=${encodeURIComponent(state.slug)}&lang=${encodeURIComponent(lang)}`;
    btn.innerHTML = `
      <span style="font-weight:500;">${lang}</span>
      <span style="color:var(--gold); font-size:0.85rem;">Open Chat →</span>
    `;
    optionsGrid.appendChild(btn);
  });

  modal.classList.add("is-open");
}

// ------------------------------------------------------------
// 4. Interactive Live Financial Calculator (On-Page Preview)
// ------------------------------------------------------------
function initCalculatorPreview() {
  const sRevenue = document.getElementById("slider-revenue");
  const sEmi = document.getElementById("slider-emi");
  const sFixed = document.getElementById("slider-fixed");
  const sMargin = document.getElementById("slider-margin");

  const dRevenue = document.getElementById("disp-revenue");
  const dEmi = document.getElementById("disp-emi");
  const dFixed = document.getElementById("disp-fixed");
  const dMargin = document.getElementById("disp-margin");

  const rLoan = document.getElementById("res-loan");
  const rBreakEven = document.getElementById("res-breakeven");
  const rCapacity = document.getElementById("res-capacity");

  if (!sRevenue) return;

  function update() {
    const rev = parseFloat(sRevenue.value) || 40000;
    const emi = parseFloat(sEmi.value) || 0;
    const fixed = parseFloat(sFixed.value) || 12000;
    const margin = parseFloat(sMargin.value) || 150;

    dRevenue.textContent = `₹${rev.toLocaleString("en-IN")}`;
    dEmi.textContent = `₹${emi.toLocaleString("en-IN")}`;
    dFixed.textContent = `₹${fixed.toLocaleString("en-IN")}`;
    dMargin.textContent = `₹${margin.toLocaleString("en-IN")}`;

    // Available monthly repayment capacity at 50% FOIR (RBI norm)
    const maxAllowableEmi = rev * 0.50;
    const capacity = Math.max(0, maxAllowableEmi - emi);

    // Present value estimate at 10% interest for 3 years
    // Factor: approx 30.5x of monthly capacity
    const safeLoan = Math.round(capacity * 30.5);

    // Break-even units = fixed costs / unit margin
    const beUnits = margin > 0 ? Math.ceil(fixed / margin) : 0;
    const dailyTarget = Math.ceil(beUnits / 26);

    rLoan.textContent = `₹${safeLoan.toLocaleString("en-IN")}`;
    rBreakEven.textContent = `${beUnits} Units`;
    rCapacity.textContent = `₹${Math.round(capacity).toLocaleString("en-IN")} / mo`;
  }

  sRevenue.addEventListener("input", update);
  sEmi.addEventListener("input", update);
  sFixed.addEventListener("input", update);
  sMargin.addEventListener("input", update);

  update();
}
