/* ── File drop zone ─────────────────────────────────────────────── */
const fileInput  = document.getElementById('resumeFile');
const fileDrop   = document.getElementById('fileDrop');
const dropInner  = document.getElementById('dropInner');
const fileChosen = document.getElementById('fileChosen');
const fileNameEl = document.getElementById('fileName');

if (fileInput) {
  fileInput.addEventListener('change', () => {
    const file = fileInput.files[0];
    if (file) showFile(file.name);
  });
}

if (fileDrop) {
  fileDrop.addEventListener('dragover', e => {
    e.preventDefault();
    fileDrop.classList.add('drag-over');
  });
  fileDrop.addEventListener('dragleave', () => fileDrop.classList.remove('drag-over'));
  fileDrop.addEventListener('drop', e => {
    e.preventDefault();
    fileDrop.classList.remove('drag-over');
    const file = e.dataTransfer.files[0];
    if (file) {
      fileInput.files = e.dataTransfer.files;
      showFile(file.name);
    }
  });
}

function showFile(name) {
  if (dropInner)  dropInner.style.display  = 'none';
  if (fileChosen) fileChosen.style.display = 'flex';
  if (fileNameEl) fileNameEl.textContent   = name;
}

/* ── Character / word counter ───────────────────────────────────── */
const jdText    = document.getElementById('jdText');
const charCount = document.getElementById('charCount');
const wordCount = document.getElementById('wordCount');

if (jdText) {
  jdText.addEventListener('input', updateCounts);
  updateCounts();
}

function updateCounts() {
  const text  = jdText ? jdText.value : '';
  const chars = text.length;
  const words = text.trim() ? text.trim().split(/\s+/).length : 0;
  if (charCount) charCount.textContent = chars.toLocaleString() + ' characters';
  if (wordCount) wordCount.textContent = words.toLocaleString() + ' words';
}

/* ── Loading state on submit ────────────────────────────────────── */
const form      = document.getElementById('analyzeForm');
const submitBtn = document.getElementById('submitBtn');

if (form) {
  form.addEventListener('submit', () => {
    if (submitBtn) {
      submitBtn.classList.add('loading');
      submitBtn.querySelector('.btn-label').textContent = 'Analyzing';
    }
  });
}

/* ── Score ring animation ───────────────────────────────────────── */
const ring = document.querySelector('.score-ring');
if (ring) {
  const score = parseFloat(
    document.querySelector('.score-value')?.textContent || '0'
  );
  ring.style.setProperty('--pct', score);
}
