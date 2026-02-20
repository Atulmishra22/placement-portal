<script setup>
import { ref, computed } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const step = ref(1)
const selectedRole = ref('')

const formData = ref({
  // Common fields
  email: '',
  password: '',
  confirmPassword: '',
  role: '',
  
  // Student fields
  first_name: '',
  last_name: '',
  enrollment_number: '',
  department: '',
  course: '',
  batch_year: new Date().getFullYear(),
  
  // Company fields
  company_name: '',
  contact_person: '',
  industry: '',
  website: '',
  description: ''
})

const error = ref('')
const loading = ref(false)

const selectRole = (role) => {
  selectedRole.value = role
  formData.value.role = role
  step.value = 2
}

const goBack = () => {
  if (step.value > 1) {
    step.value--
  }
}

const validateStep = () => {
  error.value = ''
  
  if (step.value === 2) {
    if (!formData.value.email || !formData.value.password || !formData.value.confirmPassword) {
      error.value = 'Please fill in all required fields'
      return false
    }
    if (formData.value.password !== formData.value.confirmPassword) {
      error.value = 'Passwords do not match'
      return false
    }
    if (formData.value.password.length < 6) {
      error.value = 'Password must be at least 6 characters long'
      return false
    }
  }
  
  if (step.value === 3) {
    if (selectedRole.value === 'student') {
      if (!formData.value.first_name || !formData.value.last_name) {
        error.value = 'Please provide your name'
        return false
      }
    } else if (selectedRole.value === 'company') {
      if (!formData.value.company_name || !formData.value.contact_person) {
        error.value = 'Please provide company details'
        return false
      }
    }
  }
  
  return true
}

const nextStep = () => {
  if (validateStep()) {
    if (step.value < 3) {
      step.value++
    } else {
      handleSubmit()
    }
  }
}

const handleSubmit = async () => {
  if (!validateStep()) return
  
  try {
    loading.value = true
    await authStore.register(formData.value)
    
    // Redirect based on role
    if (formData.value.role === 'admin') {
      router.push('/admin')
    } else {
      router.push('/dashboard')
    }
  } catch (err) {
    error.value = err.response?.data?.message || 'Registration failed. Please try again.'
  } finally {
    loading.value = false
  }
}

const currentYear = new Date().getFullYear()
const yearOptions = computed(() => {
  const years = []
  for (let i = currentYear - 4; i <= currentYear + 4; i++) {
    years.push(i)
  }
  return years
})
</script>

<template>
  <div class="register-page">
    <div class="register-container">
      <!-- Progress indicator -->
      <div class="progress-bar">
        <div class="progress-step" :class="{ active: step >= 1, complete: step > 1 }">
          <div class="step-circle">1</div>
          <span class="step-label">Role</span>
        </div>
        <div class="progress-line" :class="{ filled: step >= 2 }"></div>
        <div class="progress-step" :class="{ active: step >= 2, complete: step > 2 }">
          <div class="step-circle">2</div>
          <span class="step-label">Account</span>
        </div>
        <div class="progress-line" :class="{ filled: step >= 3 }"></div>
        <div class="progress-step" :class="{ active: step >= 3 }">
          <div class="step-circle">3</div>
          <span class="step-label">Details</span>
        </div>
      </div>

      <!-- Header -->
      <div class="register-header">
        <RouterLink to="/" class="logo">
          <span class="bracket">[</span>placement_portal<span class="bracket">]</span>
        </RouterLink>
        <p class="tagline">Create your account in 3 simple steps</p>
      </div>

      <!-- Error Alert -->
      <div v-if="error" class="alert-error">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
          <circle cx="10" cy="10" r="8" stroke="currentColor" stroke-width="2"/>
          <path d="M10 6v4m0 2h0" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        {{ error }}
      </div>

      <!-- Step 1: Role Selection -->
      <div v-if="step === 1" class="step-content" key="step1">
        <h2 class="step-title">I am joining as a...</h2>
        <div class="role-grid">
          <button @click="selectRole('student')" class="role-box">
            <div class="role-icon">
              <svg width="56" height="56" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="14" y="24" width="28" height="4" fill="currentColor"/>
                <path d="M28 16L10 24L28 32L46 24L28 16Z" fill="currentColor"/>
                <path d="M10 28V36L28 44L46 36V28" stroke="currentColor" stroke-width="2"/>
                <rect x="26" y="20" width="4" height="4" fill="#0066FF"/>
              </svg>
            </div>
            <div class="role-name">Student</div>
            <div class="role-description">Looking for placement opportunities and career growth</div>
            <div class="role-arrow">→</div>
          </button>
          <button @click="selectRole('company')" class="role-box">
            <div class="role-icon">
              <svg width="56" height="56" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="16" y="12" width="24" height="32" fill="none" stroke="currentColor" stroke-width="2"/>
                <rect x="20" y="18" width="4" height="4" fill="currentColor"/>
                <rect x="28" y="18" width="4" height="4" fill="currentColor"/>
                <rect x="20" y="26" width="4" height="4" fill="#0066FF"/>
                <rect x="28" y="26" width="4" height="4" fill="currentColor"/>
                <rect x="20" y="34" width="4" height="4" fill="currentColor"/>
                <rect x="28" y="34" width="4" height="4" fill="currentColor"/>
                <rect x="24" y="38" width="8" height="6" fill="currentColor"/>
              </svg>
            </div>
            <div class="role-name">Company</div>
            <div class="role-description">Recruiting talented students for our organization</div>
            <div class="role-arrow">→</div>
          </button>
        </div>
      </div>

      <!-- Step 2: Account Details -->
      <div v-if="step === 2" class="step-content" key="step2">
        <button @click="goBack" class="back-btn">← Back</button>
        <h2 class="step-title">Create your account</h2>
        
        <form @submit.prevent="nextStep" class="register-form">
          <div class="form-field">
            <label>Email Address *</label>
            <input 
              v-model="formData.email" 
              type="email" 
              required 
              placeholder="you@example.com"
              autocomplete="email"
            />
          </div>

          <div class="form-row">
            <div class="form-field">
              <label>Password *</label>
              <input 
                v-model="formData.password" 
                type="password" 
                required 
                minlength="6"
                placeholder="Min. 6 characters"
                autocomplete="new-password"
              />
            </div>

            <div class="form-field">
              <label>Confirm Password *</label>
              <input 
                v-model="formData.confirmPassword" 
                type="password" 
                required 
                placeholder="Repeat password"
                autocomplete="new-password"
              />
            </div>
          </div>

          <button type="submit" class="next-btn">
            Continue →
          </button>
        </form>
      </div>

      <!-- Step 3: Student Details -->
      <div v-if="step === 3 && selectedRole === 'student'" class="step-content" key="step3-student">
        <button @click="goBack" class="back-btn">← Back</button>
        <h2 class="step-title">Tell us about yourself</h2>
        
        <form @submit.prevent="nextStep" class="register-form">
          <div class="form-row">
            <div class="form-field">
              <label>First Name *</label>
              <input 
                v-model="formData.first_name" 
                type="text" 
                required 
                placeholder="John"
              />
            </div>

            <div class="form-field">
              <label>Last Name *</label>
              <input 
                v-model="formData.last_name" 
                type="text" 
                required 
                placeholder="Doe"
              />
            </div>
          </div>

          <div class="form-field">
            <label>Enrollment Number</label>
            <input 
              v-model="formData.enrollment_number" 
              type="text" 
              placeholder="e.g., 2021CS001"
            />
          </div>

          <div class="form-row">
            <div class="form-field">
              <label>Department</label>
              <input 
                v-model="formData.department" 
                type="text" 
                placeholder="e.g., Computer Science"
              />
            </div>

            <div class="form-field">
              <label>Course</label>
              <input 
                v-model="formData.course" 
                type="text" 
                placeholder="e.g., B.Tech"
              />
            </div>
          </div>

          <div class="form-field">
            <label>Batch Year</label>
            <select v-model="formData.batch_year">
              <option v-for="year in yearOptions" :key="year" :value="year">
                {{ year }}
              </option>
            </select>
          </div>

          <button type="submit" :disabled="loading" class="submit-btn">
            <span v-if="!loading">Create Account ✓</span>
            <span v-else class="spinner-text">
              <div class="spinner"></div>
              Creating...
            </span>
          </button>
        </form>
      </div>

      <!-- Step 3: Company Details -->
      <div v-if="step === 3 && selectedRole === 'company'" class="step-content" key="step3-company">
        <button @click="goBack" class="back-btn">← Back</button>
        <h2 class="step-title">Company information</h2>
        
        <form @submit.prevent="nextStep" class="register-form">
          <div class="form-field">
            <label>Company Name *</label>
            <input 
              v-model="formData.company_name" 
              type="text" 
              required 
              placeholder="Acme Corporation"
            />
          </div>

          <div class="form-field">
            <label>Contact Person *</label>
            <input 
              v-model="formData.contact_person" 
              type="text" 
              required 
              placeholder="Full name of HR representative"
            />
          </div>

          <div class="form-row">
            <div class="form-field">
              <label>Industry</label>
              <input 
                v-model="formData.industry" 
                type="text" 
                placeholder="e.g., Technology"
              />
            </div>

            <div class="form-field">
              <label>Website</label>
              <input 
                v-model="formData.website" 
                type="url" 
                placeholder="https://company.com"
              />
            </div>
          </div>

          <div class="form-field">
            <label>Company Description</label>
            <textarea 
              v-model="formData.description" 
              rows="4" 
              placeholder="Brief description of your company and what you do..."
            ></textarea>
          </div>

          <button type="submit" :disabled="loading" class="submit-btn">
            <span v-if="!loading">Create Account ✓</span>
            <span v-else class="spinner-text">
              <div class="spinner"></div>
              Creating...
            </span>
          </button>
        </form>
      </div>

      <!-- Footer -->
      <div class="register-footer">
        <p>
          Already have an account? 
          <RouterLink to="/login" class="login-link">Sign in here</RouterLink>
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.register-page {
  min-height: 100vh;
  background: var(--color-paper);
  background-image: 
    repeating-linear-gradient(90deg, transparent, transparent 2px, rgba(10, 14, 39, 0.02) 2px, rgba(10, 14, 39, 0.02) 4px),
    repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(10, 14, 39, 0.02) 2px, rgba(10, 14, 39, 0.02) 4px);
  background-size: 40px 40px;
  padding: 3rem 1.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-body);
  position: relative;
}

.register-page::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle at 30% 50%, rgba(0, 102, 255, 0.03) 0%, transparent 50%),
              radial-gradient(circle at 70% 50%, rgba(255, 107, 53, 0.03) 0%, transparent 50%);
  animation: rotate 60s linear infinite;
  pointer-events: none;
}

@keyframes rotate {
  to { transform: rotate(360deg); }
}

.register-container {
  width: 100%;
  max-width: 700px;
  background: rgba(255, 254, 251, 0.95);
  backdrop-filter: blur(20px);
  border: 2px solid var(--color-gray-200);
  padding: 3rem;
  position: relative;
  z-index: 1;
  box-shadow: var(--shadow-brutal);
  animation: slideUp 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Progress Bar */
.progress-bar {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: var(--space-2xl);
  gap: 0.5rem;
  padding-bottom: var(--space-xl);
  border-bottom: 2px solid var(--color-gray-200);
}

.progress-step {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  opacity: 0.4;
  transition: all var(--transition-base);
}

.progress-step.active {
  opacity: 1;
}

.progress-step.complete {
  opacity: 0.7;
}

.step-circle {
  width: 44px;
  height: 44px;
  background: transparent;
  color: var(--color-gray-600);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 1rem;
  font-family: var(--font-mono);
  transition: all var(--transition-base);
  border: 2px solid var(--color-gray-300);
  position: relative;
}

.step-circle::after {
  content: '';
  position: absolute;
  inset: -4px;
  border: 2px solid transparent;
  transition: border-color var(--transition-base);
}

.progress-step.active .step-circle,
.progress-step.complete .step-circle {
  background: var(--color-ink);
  color: var(--color-paper);
  border-color: var(--color-ink);
}

.progress-step.active .step-circle::after {
  border-color: var(--color-electric);
}

.step-label {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--color-gray-600);
  font-family: var(--font-mono);
  letter-spacing: 0.05em;
  text-transform: uppercase;
}

.progress-step.active .step-label {
  color: var(--color-ink);
}

.progress-line {
  width: 60px;
  height: 2px;
  background: var(--color-gray-300);
  transition: all var(--transition-base);
  align-self: flex-start;
  margin-top: 21px; /* Centers with 44px circle: (44-2)/2 */
}

.progress-line.filled {
  background: var(--color-ink);
  position: relative;
}

.progress-line.filled::after {
  content: '';
  position: absolute;
  top: -1px;
  left: 0;
  right: 0;
  height: 4px;
  background: var(--color-electric);
  transform: scaleX(0);
  transform-origin: left;
  animation: fillLine 0.4s ease-out forwards;
}

@keyframes fillLine {
  to { transform: scaleX(1); }
}

/* Header */
.register-header {
  text-align: center;
  margin-bottom: var(--space-2xl);
}

.logo {
  display: inline-block;
  font-family: var(--font-mono);
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--color-ink);
  margin-bottom: var(--space-md);
  transition: color var(--transition-base);
  letter-spacing: -0.02em;
}

.logo:hover {
  color: var(--color-electric);
}

.bracket {
  color: var(--color-electric);
  font-weight: 700;
}

.tagline {
  font-size: 0.95rem;
  color: var(--color-gray-600);
  margin: 0;
  font-family: var(--font-body);
}

/* Alert */
.alert-error {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-lg);
  background: rgba(255, 59, 48, 0.06);
  color: var(--color-error);
  border-left: 3px solid var(--color-error);
  margin-bottom: var(--space-xl);
  font-size: 0.9rem;
  font-weight: 500;
  animation: alertSlide 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

@keyframes alertSlide {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

/* Step Content */
.step-content {
  animation: slideIn 0.5s ease;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.step-title {
  font-size: 1.75rem;
  font-weight: 700;
  color: var(--color-ink);
  margin-bottom: var(--space-2xl);
  text-align: center;
  font-family: var(--font-display);
}

.back-btn {
  background: transparent;
  border: none;
  color: var(--color-electric);
  font-size: 0.9rem;
  font-weight: 600;
  font-family: var(--font-mono);
  letter-spacing: 0.02em;
  text-transform: uppercase;
  cursor: pointer;
  margin-bottom: var(--space-lg);
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  transition: all var(--transition-base);
  padding: var(--space-sm) 0;
}

.back-btn:hover {
  color: var(--color-ink);
  transform: translateX(-4px);
}

/* Role Selection */
.role-grid {
  display: grid;
  gap: var(--space-lg);
}

.role-box {
  background: var(--color-paper);
  border: 2px solid var(--color-gray-300);
  padding: var(--space-2xl);
  cursor: pointer;
  transition: all var(--transition-base);
  text-align: left;
  position: relative;
}

.role-box::after {
  content: '';
  position: absolute;
  inset: -4px;
  border: 2px solid transparent;
  transition: border-color var(--transition-base);
  pointer-events: none;
}

.role-box:hover {
  border-color: var(--color-ink);
  box-shadow: 4px 4px 0 rgba(10, 14, 39, 0.1);
  transform: translate(-2px, -2px);
}

.role-box:hover::after {
  border-color: var(--color-electric);
}

.role-box:hover .role-arrow {
  transform: translateX(8px);
}

.role-icon {
  width: 56px;
  height: 56px;
  margin-bottom: var(--space-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--color-ink);
  transition: all var(--transition-base);
}

.role-box:hover .role-icon {
  transform: scale(1.05);
  color: var(--color-electric);
}

.role-icon svg {
  width: 100%;
  height: 100%;
}

.role-name {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
  display: block;
  font-family: var(--font-display);
}

.role-description {
  color: var(--color-gray-600);
  font-size: 1rem;
  line-height: 1.6;
  margin-bottom: var(--space-md);
  display: block;
  font-family: var(--font-body);
}

.role-arrow {
  font-size: 1.5rem;
  color: var(--color-electric);
  font-weight: 700;
  transition: transform var(--transition-base);
  display: inline-block;
  font-family: var(--font-mono);
}

/* Form */
.register-form {
  display: flex;
  flex-direction: column;
  gap: var(--space-lg);
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-lg);
}

.form-field {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

.form-field label {
  font-weight: 600;
  font-size: 0.9rem;
  color: var(--color-ink);
  font-family: var(--font-mono);
  letter-spacing: 0.02em;
  text-transform: uppercase;
}

.form-field input,
.form-field select,
.form-field textarea {
  padding: var(--space-md) var(--space-lg);
  border: 2px solid var(--color-gray-300);
  font-size: 1rem;
  font-family: var(--font-body);
  color: var(--color-ink);
  background: var(--color-paper);
  transition: all var(--transition-base);
  outline: none;
}

.form-field input:focus,
.form-field select:focus,
.form-field textarea:focus {
  border-color: var(--color-ink);
  box-shadow: 3px 3px 0 var(--color-electric);
  transform: translate(-2px, -2px);
}

.form-field textarea {
  resize: vertical;
  min-height: 100px;
  font-family: var(--font-body);
  line-height: 1.6;
}

/* Buttons */
.next-btn,
.submit-btn {
  padding: var(--space-md) var(--space-2xl);
  background: var(--color-ink);
  color: var(--color-paper);
  font-size: 1rem;
  font-weight: 700;
  font-family: var(--font-mono);
  letter-spacing: 0.05em;
  text-transform: uppercase;
  border: 2px solid var(--color-ink);
  cursor: pointer;
  transition: all var(--transition-base);
  margin-top: var(--space-lg);
}

.next-btn:hover,
.submit-btn:hover:not(:disabled) {
  box-shadow: 4px 4px 0 var(--color-electric);
  transform: translate(-2px, -2px);
}

.next-btn:active,
.submit-btn:active:not(:disabled) {
  box-shadow: 2px 2px 0 var(--color-electric);
  transform: translate(-1px, -1px);
}

.submit-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

.spinner-text {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
}

.spinner {
  width: 18px;
  height: 18px;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-top-color: var(--color-paper);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* Footer */
.register-footer {
  margin-top: var(--space-2xl);
  padding-top: var(--space-xl);
  border-top: 2px solid var(--color-gray-200);
  text-align: center;
}

.register-footer p {
  color: var(--color-gray-600);
  margin: 0;
  font-size: 0.95rem;
  font-family: var(--font-body);
}

.login-link {
  color: var(--color-electric);
  font-weight: 600;
  margin-left: 0.3rem;
  transition: color var(--transition-base);
  position: relative;
}

.login-link:hover {
  color: var(--color-ink);
  text-decoration: none;
}

/* Responsive */
@media (max-width: 768px) {
  .register-container {
    padding: 2rem 1.5rem;
  }

  .progress-bar {
    transform: scale(0.85);
  }

  .progress-line {
    width: 50px;
  }

  .step-title {
    font-size: 1.5rem;
  }

  .form-row {
    grid-template-columns: 1fr;
  }

  .role-box {
    padding: 2rem;
  }

  .role-icon {
    font-size: 2.5rem;
  }
}
</style>

