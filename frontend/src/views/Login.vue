<script setup>
import { ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const formData = ref({
  email: '',
  password: ''
})

const error = ref('')
const loading = ref(false)

const handleSubmit = async () => {
  try {
    error.value = ''
    loading.value = true
    const response = await authStore.login(formData.value)
    
    // Redirect based on user role
    if (response.user.role === 'admin') {
      router.push('/admin')
    } else {
      router.push('/dashboard')
    }
  } catch (err) {
    error.value = err.response?.data?.message || 'Login failed. Please check your credentials.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="auth-page">
    <div class="auth-container">
      <!-- Left Side - Branding -->
      <div class="auth-branding grain-overlay">
        <div class="brand-content">
          <RouterLink to="/" class="logo">
            <span class="logo-bracket">[</span>
            <span class="logo-text">Placement Portal</span>
            <span class="logo-bracket">]</span>
          </RouterLink>
          <h2 class="brand-title">Welcome Back</h2>
          <p class="brand-description">
            Sign in to access your dashboard and continue your journey towards 
            discovering amazing career opportunities.
          </p>
          <div class="brand-decoration">
            <div class="deco-line"></div>
            <div class="deco-circle"></div>
          </div>
        </div>
      </div>

      <!-- Right Side - Form -->
      <div class="auth-form-side">
        <div class="form-container">
          <div class="form-header">
            <h1>Sign In</h1>
            <p>Enter your credentials to access your account</p>
          </div>

          <form @submit.prevent="handleSubmit" class="auth-form">
            <div v-if="error" class="alert alert-error">
              <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
                <circle cx="10" cy="10" r="8" stroke="currentColor" stroke-width="2"/>
                <path d="M10 6v4m0 2v.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
              </svg>
              <span>{{ error }}</span>
            </div>

            <div class="form-group">
              <label for="email" class="form-label">
                Email Address
                <span class="required">*</span>
              </label>
              <input
                id="email"
                v-model="formData.email"
                type="email"
                required
                class="form-input"
                placeholder="you@example.com"
                autocomplete="email"
              />
            </div>

            <div class="form-group">
              <div class="label-row">
                <label for="password" class="form-label">
                  Password
                  <span class="required">*</span>
                </label>
                <a href="#" class="forgot-link">Forgot password?</a>
              </div>
              <input
                id="password"
                v-model="formData.password"
                type="password"
                required
                class="form-input"
                placeholder="Enter your password"
                autocomplete="current-password"
              />
            </div>

            <button 
              type="submit" 
              :disabled="loading" 
              class="btn-submit"
            >
              <span v-if="!loading">Sign In</span>
              <span v-else class="loading-state">
                <span class="spinner"></span>
                Signing in...
              </span>
            </button>
          </form>

          <div class="form-footer">
            <p class="footer-text">
              Don't have an account?
              <RouterLink to="/register" class="footer-link">Create one now</RouterLink>
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.auth-page {
  min-height: 100vh;
  display: flex;
  align-items: stretch;
  background: var(--color-paper);
}

.auth-container {
  display: flex;
  width: 100%;
  min-height: 100vh;
}

/* Left Branding Side */
.auth-branding {
  flex: 1;
  background: linear-gradient(135deg, var(--color-ink) 0%, var(--color-navy) 100%);
  color: var(--color-paper);
  padding: var(--space-3xl);
  display: flex;
  flex-direction: column;
  justify-content: center;
  position: relative;
  overflow: hidden;
}

.brand-content {
  max-width: 500px;
  position: relative;
  z-index: 2;
}

.logo {
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 1.1rem;
  color: var(--color-paper);
  letter-spacing: -0.02em;
  display: inline-block;
  margin-bottom: var(--space-3xl);
}
.logo-bracket {
  color: var(--color-electric);
}

.logo:hover {
  color: var(--color-amber);
}

.brand-title {
  font-size: clamp(2.5rem, 5vw, 4rem);
  margin-bottom: var(--space-lg);
  color: var(--color-paper);
}

.brand-description {
  font-size: 1.15rem;
  line-height: 1.7;
  color: rgba(250, 248, 245, 0.8);
  margin-bottom: var(--space-2xl);
}

.brand-decoration {
  position: relative;
  margin-top: var(--space-3xl);
}

.deco-line {
  width: 120px;
  height: 3px;
  background: var(--color-amber);
  border-radius: 2px;
}

.deco-circle {
  position: absolute;
  right: 100px;
  bottom: -100px;
  width: 300px;
  height: 300px;
  border: 2px solid rgba(0, 102, 255, 0.2);
  border-radius: 50%;
}

/* Right Form Side */
.auth-form-side {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: var(--space-3xl) var(--space-xl);
  background: var(--color-paper);
}

.form-container {
  width: 100%;
  max-width: 480px;
  animation: fadeInUp 0.6s ease-out;
}

.form-header {
  margin-bottom: var(--space-2xl);
}

.form-header h1 {
  font-size: 2.5rem;
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
}

.form-header p {
  font-size: 1.05rem;
  color: var(--color-gray-600);
}

/* Form */
.auth-form {
  display: flex;
  flex-direction: column;
  gap: var(--space-lg);
}

.alert {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-lg);
  border-radius: 8px;
  font-size: 0.95rem;
  animation: slideInDown 0.3s ease-out;
}

@keyframes slideInDown {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.alert-error {
  background: rgba(255, 59, 48, 0.1);
  color: var(--color-error);
  border: 1px solid rgba(255, 59, 48, 0.2);
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

.label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.form-label {
  font-weight: 600;
  font-size: 0.95rem;
  color: var(--color-ink);
  display: flex;
  align-items: center;
  gap: 4px;
}

.required {
  color: var(--color-error);
}

.forgot-link {
  font-size: 0.9rem;
  color: var(--color-electric);
  font-weight: 600;
}

.forgot-link:hover {
  text-decoration: underline;
}

.form-input {
  padding: var(--space-md) var(--space-lg);
  border: 2px solid var(--color-gray-200);
  border-radius: 8px;
  font-size: 1rem;
  background: var(--color-paper);
  color: var(--color-ink);
  transition: all var(--transition-fast);
}

.form-input::placeholder {
  color: var(--color-gray-300);
}

.form-input:hover {
  border-color: var(--color-gray-300);
}

.form-input:focus {
  border-color: var(--color-electric);
  background: white;
  box-shadow: 0 0 0 4px rgba(0, 102, 255, 0.1);
}

/* Submit Button */
.btn-submit {
  margin-top: var(--space-md);
  padding: var(--space-lg) var(--space-xl);
  background: var(--color-ink);
  color: var(--color-paper);
  font-size: 1.05rem;
  font-weight: 700;
  border-radius: 8px;
  box-shadow: var(--shadow-brutal);
  transition: all var(--transition-base);
}

.btn-submit:hover:not(:disabled) {
  transform: translate(-2px, -2px);
  box-shadow: 8px 8px 0 rgba(10, 14, 39, 0.15);
}

.btn-submit:active:not(:disabled) {
  transform: translate(0, 0);
  box-shadow: 4px 4px 0 rgba(10, 14, 39, 0.15);
}

.btn-submit:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

.loading-state {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
}

.spinner {
  display: inline-block;
  width: 16px;
  height: 16px;
  border: 2px solid rgba(250, 248, 245, 0.3);
  border-top-color: var(--color-paper);
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

/* Footer */
.form-footer {
  margin-top: var(--space-2xl);
  padding-top: var(--space-2xl);
  border-top: 1px solid var(--color-gray-200);
}

.footer-text {
  text-align: center;
  color: var(--color-gray-600);
  margin: 0;
}

.footer-link {
  color: var(--color-electric);
  font-weight: 600;
  margin-left: var(--space-xs);
}

.footer-link:hover {
  text-decoration: underline;
}

/* Responsive */
@media (max-width: 1024px) {
  .auth-branding {
    display: none;
  }

  .auth-form-side {
    flex: 1;
  }
}

@media (max-width: 640px) {
  .auth-form-side {
    padding: var(--space-xl) var(--space-lg);
  }

  .form-header h1 {
    font-size: 2rem;
  }
}
</style>
