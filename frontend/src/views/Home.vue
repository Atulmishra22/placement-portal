<script setup>
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { onMounted, ref } from 'vue'

const authStore = useAuthStore()
const isLoaded = ref(false)

onMounted(() => {
  setTimeout(() => {
    isLoaded.value = true
  }, 100)
})
</script>

<template>
  <div class="home">
    <!-- Navigation Bar -->
    <nav class="nav-bar">
      <div class="nav-content">
        <div class="logo">
          <span class="logo-bracket">[</span>
          <span class="logo-text">Placement Portal</span>
          <span class="logo-bracket">]</span>
        </div>
        <div class="nav-links">
          <template v-if="!authStore.isAuthenticated">
            <RouterLink to="/login" class="nav-link">Sign In</RouterLink>
            <RouterLink to="/register" class="nav-link nav-link-primary">Get Started</RouterLink>
          </template>
          <template v-else>
            <RouterLink to="/dashboard" class="nav-link nav-link-primary">Dashboard</RouterLink>
          </template>
        </div>
      </div>
    </nav>

    <!-- Hero Section -->
    <header class="hero grain-overlay">
      <div class="hero-content">
        <div class="hero-label" :class="{ 'show': isLoaded }">
          <span class="label-mono">// Career Platform</span>
          <div class="label-line"></div>
        </div>
        <h1 class="hero-title" :class="{ 'show': isLoaded }">
          Where Talent<br>
          <span class="title-accent">Meets</span> Opportunity
        </h1>
        <p class="hero-description" :class="{ 'show': isLoaded }">
          A modern placement platform connecting students with their dream careers 
          and helping companies discover exceptional talent.
        </p>
        <div class="hero-actions" :class="{ 'show': isLoaded }">
          <RouterLink v-if="!authStore.isAuthenticated" to="/register" class="btn btn-primary">
            <span>Start Your Journey</span>
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path d="M4 10h12m0 0l-5-5m5 5l-5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </RouterLink>
          <RouterLink v-else to="/dashboard" class="btn btn-primary">
            <span>Go to Dashboard</span>
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path d="M4 10h12m0 0l-5-5m5 5l-5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </RouterLink>
          <RouterLink to="/jobs" class="btn btn-secondary">
            Browse Opportunities
          </RouterLink>
        </div>
      </div>
      
      <!-- Decorative Elements -->
      <div class="hero-decoration">
        <div class="deco-circle deco-1"></div>
        <div class="deco-circle deco-2"></div>
        <div class="deco-square"></div>
      </div>
    </header>

    <!-- Stats Section -->
    <section class="stats-section">
      <div class="stats-grid">
        <div class="stat-item" style="animation-delay: 0.1s">
          <div class="stat-number">500+</div>
          <div class="stat-label">Active Companies</div>
        </div>
        <div class="stat-item" style="animation-delay: 0.2s">
          <div class="stat-number">2,500+</div>
          <div class="stat-label">Students Placed</div>
        </div>
        <div class="stat-item" style="animation-delay: 0.3s">
          <div class="stat-number">1,200+</div>
          <div class="stat-label">Open Positions</div>
        </div>
        <div class="stat-item" style="animation-delay: 0.4s">
          <div class="stat-number">95%</div>
          <div class="stat-label">Success Rate</div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section class="features">
      <div class="features-container">
        <div class="section-header">
          <h2>Built for Everyone</h2>
          <p class="section-subtitle">Three distinct experiences, one powerful platform</p>
        </div>

        <div class="feature-grid">
          <div class="feature-card feature-students">
            <div class="feature-icon">
              <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
                <rect x="8" y="8" width="24" height="24" stroke="currentColor" stroke-width="2"/>
                <circle cx="20" cy="18" r="5" stroke="currentColor" stroke-width="2"/>
                <path d="M12 28c0-4 4-6 8-6s8 2 8 6" stroke="currentColor" stroke-width="2"/>
              </svg>
            </div>
            <h3>For Students</h3>
            <p>Build your profile, showcase your skills, and apply to opportunities that match your ambitions.</p>
            <ul class="feature-list">
              <li>Create compelling profiles</li>
              <li>Smart job matching</li>
              <li>Track applications</li>
              <li>Resume builder</li>
            </ul>
          </div>

          <div class="feature-card feature-companies">
            <div class="feature-icon">
              <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
                <rect x="8" y="10" width="24" height="22" stroke="currentColor" stroke-width="2"/>
                <line x1="8" y1="16" x2="32" y2="16" stroke="currentColor" stroke-width="2"/>
                <line x1="20" y1="16" x2="20" y2="32" stroke="currentColor" stroke-width="2"/>
              </svg>
            </div>
            <h3>For Companies</h3>
            <p>Find exceptional talent, post positions, and manage your recruitment pipeline efficiently.</p>
            <ul class="feature-list">
              <li>Post job openings</li>
              <li>Filter candidates</li>
              <li>Manage applications</li>
              <li>Analytics dashboard</li>
            </ul>
          </div>

          <div class="feature-card feature-admin">
            <div class="feature-icon">
              <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
                <circle cx="20" cy="20" r="12" stroke="currentColor" stroke-width="2"/>
                <line x1="20" y1="14" x2="20" y2="20" stroke="currentColor" stroke-width="2"/>
                <line x1="14" y1="20" x2="20" y2="20" stroke="currentColor" stroke-width="2"/>
              </svg>
            </div>
            <h3>Easy Management</h3>
            <p>Comprehensive admin tools to oversee the entire platform and ensure smooth operations.</p>
            <ul class="feature-list">
              <li>User management</li>
              <li>Platform analytics</li>
              <li>Content moderation</li>
              <li>System controls</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="cta-section grain-overlay">
      <div class="cta-content">
        <h2>Ready to Get Started?</h2>
        <p>Join thousands of students and companies already using our platform</p>
        <div class="cta-buttons">
          <RouterLink v-if="!authStore.isAuthenticated" to="/register" class="btn btn-large btn-amber">
            Create Free Account
          </RouterLink>
          <RouterLink to="/login" class="btn btn-large btn-outline">
            Sign In
          </RouterLink>
        </div>
      </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
      <div class="footer-content">
        <div class="footer-brand">
          <div class="logo">
            <span class="logo-bracket">[</span>
            <span class="logo-text">Placement Portal</span>
            <span class="logo-bracket">]</span>
          </div>
          <p>Connecting talent with opportunity since 2026</p>
        </div>
        <div class="footer-copy">
          <span class="footer-mono">© 2026 — All rights reserved</span>
        </div>
      </div>
    </footer>
  </div>
</template>

<style scoped>
.home {
  min-height: 100vh;
  background: var(--color-paper);
}

/* Navigation */
.nav-bar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 100;
  background: rgba(250, 248, 245, 0.95);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--color-gray-200);
}

.nav-content {
  max-width: 1400px;
  margin: 0 auto;
  padding: var(--space-lg) var(--space-xl);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 1.1rem;
  color: var(--color-ink);
  letter-spacing: -0.02em;
}

.logo-bracket {
  color: var(--color-electric);
  font-weight: 700;
}

.nav-links {
  display: flex;
  gap: var(--space-md);
  align-items: center;
}

.nav-link {
  font-weight: 600;
  font-size: 0.95rem;
  padding: var(--space-sm) var(--space-lg);
  border-radius: 6px;
  transition: all var(--transition-fast);
  color: var(--color-ink);
}

.nav-link:hover {
  background: var(--color-gray-100);
}

.nav-link-primary {
  background: var(--color-ink);
  color: var(--color-paper);
}

.nav-link-primary:hover {
  background: var(--color-navy);
  transform: translateY(-1px);
}

/* Hero Section */
.hero {
  position: relative;
  min-height: 100vh;
  display: flex;
  align-items: center;
  padding: calc(80px + var(--space-2xl)) var(--space-xl) var(--space-3xl);
  background: linear-gradient(135deg, var(--color-cream) 0%, var(--color-paper) 50%, #FFF9F0 100%);
  overflow: hidden;
}

.hero-content {
  max-width: 1400px;
  margin: 0 auto;
  position: relative;
  z-index: 2;
}

.hero-label {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  margin-bottom: var(--space-xl);
  opacity: 0;
  transform: translateY(20px);
  transition: all 0.6s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.hero-label.show {
  opacity: 1;
  transform: translateY(0);
}

.label-mono {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  color: var(--color-electric);
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
}

.label-line {
  width: 60px;
  height: 2px;
  background: var(--color-amber);
}

.hero-title {
  font-size: clamp(3rem, 10vw, 7rem);
  line-height: 1.05;
  margin-bottom: var(--space-xl);
  color: var(--color-ink);
  max-width: 900px;
  opacity: 0;
  transform: translateY(30px);
  transition: all 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94) 0.1s;
}

.hero-title.show {
  opacity: 1;
  transform: translateY(0);
}

.title-accent {
  color: var(--color-electric);
  font-style: italic;
}

.hero-description {
  font-size: clamp(1.1rem, 2vw, 1.35rem);
  line-height: 1.6;
  color: var(--color-gray-600);
  margin-bottom: var(--space-2xl);
  max-width: 600px;
  opacity: 0;
  transform: translateY(30px);
  transition: all 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94) 0.2s;
}

.hero-description.show {
  opacity: 1;
  transform: translateY(0);
}

.hero-actions {
  display: flex;
  gap: var(--space-lg);
  flex-wrap: wrap;
  opacity: 0;
  transform: translateY(30px);
  transition: all 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94) 0.3s;
}

.hero-actions.show {
  opacity: 1;
  transform: translateY(0);
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-lg) var(--space-xl);
  font-weight: 700;
  font-size: 1rem;
  border-radius: 8px;
  transition: all var(--transition-base);
  border: 2px solid transparent;
}

.btn-primary {
  background: var(--color-ink);
  color: var(--color-paper);
  box-shadow: var(--shadow-brutal);
}

.btn-primary:hover {
  transform: translate(-2px, -2px);
  box-shadow: 8px 8px 0 rgba(10, 14, 39, 0.15);
}

.btn-secondary {
  background: transparent;
  color: var(--color-ink);
  border-color: var(--color-ink);
}

.btn-secondary:hover {
  background: var(--color-ink);
  color: var(--color-paper);
  transform: translateY(-2px);
}

.btn-large {
  padding: var(--space-lg) var(--space-2xl);
  font-size: 1.1rem;
}

.btn-amber {
  background: var(--color-amber);
  color: white;
  border-color: var(--color-amber);
}

.btn-amber:hover {
  background: var(--color-amber-light);
  border-color: var(--color-amber-light);
}

.btn-outline {
  background: transparent;
  border-color: var(--color-ink);
  color: var(--color-ink);
}

.btn-outline:hover {
  background: var(--color-ink);
  color: var(--color-paper);
}

/* Decorative Elements */
.hero-decoration {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 1;
}

.deco-circle {
  position: absolute;
  border: 2px solid var(--color-electric);
  border-radius: 50%;
  opacity: 0.1;
  animation: float 20s infinite ease-in-out;
}

.deco-1 {
  width: 400px;
  height: 400px;
  top: 10%;
  right: -10%;
  animation-delay: 0s;
}

.deco-2 {
  width: 300px;
  height: 300px;
  bottom: 20%;
  right: 40%;
  animation-delay: -5s;
}

.deco-square {
  position: absolute;
  width: 200px;
  height: 200px;
  right: 10%;
  top: 50%;
  border: 2px solid var(--color-amber);
  opacity: 0.08;
  transform: rotate(45deg);
  animation: rotate 30s infinite linear;
}

@keyframes float {
  0%, 100% {
    transform: translate(0, 0) scale(1);
  }
  33% {
    transform: translate(30px, -30px) scale(1.05);
  }
  66% {
    transform: translate(-20px, 20px) scale(0.95);
  }
}

@keyframes rotate {
  from {
    transform: rotate(45deg);
  }
  to {
    transform: rotate(405deg);
  }
}

/* Stats Section */
.stats-section {
  padding: var(--space-3xl) var(--space-xl);
  background: var(--color-ink);
  color: var(--color-paper);
}

.stats-grid {
  max-width: 1400px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: var(--space-2xl);
}

.stat-item {
  text-align: center;
  opacity: 0;
  animation: fadeInUp 0.6s forwards;
}

.stat-number {
  font-family: var(--font-display);
  font-size: clamp(2.5rem, 5vw, 4rem);
  font-weight: 400;
  color: var(--color-amber);
  margin-bottom: var(--space-sm);
}

.stat-label {
  font-family: var(--font-mono);
  font-size: 0.9rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  opacity: 0.8;
}

/* Features Section */
.features {
  padding: var(--space-3xl) var(--space-xl);
  background: var(--color-paper);
}

.features-container {
  max-width: 1400px;
  margin: 0 auto;
}

.section-header {
  text-align: center;
  margin-bottom: var(--space-3xl);
}

.section-header h2 {
  color: var(--color-ink);
  margin-bottom: var(--space-md);
}

.section-subtitle {
  font-size: 1.25rem;
  color: var(--color-gray-600);
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: var(--space-2xl);
}

.feature-card {
  padding: var(--space-2xl);
  background: var(--color-gray-100);
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  transition: all var(--transition-base);
  position: relative;
  overflow: hidden;
}

.feature-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 4px;
  height: 0;
  background: var(--color-electric);
  transition: height var(--transition-smooth);
}

.feature-card:hover {
  transform: translateY(-8px);
  box-shadow: var(--shadow-lg);
}

.feature-card:hover::before {
  height: 100%;
}

.feature-students:hover::before {
  background: var(--color-electric);
}

.feature-companies:hover::before {
  background: var(--color-amber);
}

.feature-admin:hover::before {
  background: var(--color-success);
}

.feature-icon {
  width: 64px;
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-paper);
  border-radius: 12px;
  margin-bottom: var(--space-lg);
  color: var(--color-ink);
  border: 2px solid var(--color-gray-300);
}

.feature-card h3 {
  font-size: 1.75rem;
  color: var(--color-ink);
  margin-bottom: var(--space-md);
}

.feature-card p {
  color: var(--color-gray-600);
  margin-bottom: var(--space-lg);
  line-height: 1.7;
}

.feature-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

.feature-list li {
  font-family: var(--font-mono);
  font-size: 0.9rem;
  color: var(--color-gray-600);
  padding-left: var(--space-lg);
  position: relative;
}

.feature-list li::before {
  content: '→';
  position: absolute;
  left: 0;
  color: var(--color-electric);
  font-weight: bold;
}

/* CTA Section */
.cta-section {
  padding: var(--space-3xl) var(--space-xl);
  background: linear-gradient(135deg, var(--color-electric) 0%, #0052CC 100%);
  color: white;
  position: relative;
}

.cta-content {
  max-width: 800px;
  margin: 0 auto;
  text-align: center;
  position: relative;
  z-index: 2;
}

.cta-content h2 {
  color: white;
  margin-bottom: var(--space-lg);
}

.cta-content p {
  font-size: 1.25rem;
  margin: 0 auto var(--space-2xl);
  opacity: 0.95;
}

.cta-buttons {
  display: flex;
  gap: var(--space-lg);
  justify-content: center;
  flex-wrap: wrap;
}

/* Footer */
.footer {
  padding: var(--space-3xl) var(--space-xl) var(--space-xl);
  background: var(--color-ink);
  color: var(--color-paper);
}

.footer-content {
  max-width: 1400px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: var(--space-xl);
}

.footer-brand p {
  margin-top: var(--space-md);
  color: var(--color-gray-300);
}

.footer .logo,
.footer .logo-text,
.footer {
  color: var(--color-paper);
}

.footer-mono {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  opacity: 0.7;
}

/* Responsive */
@media (max-width: 768px) {
  .nav-content {
    padding: var(--space-md) var(--space-lg);
  }

  .hero {
    padding: calc(60px + var(--space-xl)) var(--space-lg) var(--space-2xl);
  }

  .hero-title {
    font-size: clamp(2rem, 8vw, 3rem);
  }

  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: var(--space-lg);
  }

  .feature-grid {
    grid-template-columns: 1fr;
  }

  .footer-content {
    flex-direction: column;
    text-align: center;
  }
}
</style>
