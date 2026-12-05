// Base URL for the backend FastAPI server
const isLocalOrigin =
  window.location.protocol === "file:" ||
  !window.location.hostname ||
  window.location.hostname === "localhost" ||
  window.location.hostname === "127.0.0.1";

const API_BASE_URL = isLocalOrigin
  ? "http://127.0.0.1:8000"
  : (window.SAHAYAK_API_URL || ""); // Set window.SAHAYAK_API_URL to your deployed backend URL in production