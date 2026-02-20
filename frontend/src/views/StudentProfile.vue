<script setup>
import { ref, onMounted, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'
import api from '@/services/api'

const authStore = useAuthStore()
const loading = ref(true)
const saving = ref(false)
const error = ref('')
const success = ref('')
const isEditing = ref(false)

const profile = ref({
  first_name: '',
  last_name: '',
  phone: '',
  date_of_birth: '',
  gender: '',
  enrollment_number: '',
  department: '',
  course: '',
  batch_year: new Date().getFullYear(),
  cgpa: '',
  skills: '',
  resume_url: '',
  linkedin_url: '',
  github_url: ''
})

const fullName = computed(() => {
  return `${profile.value.first_name} ${profile.value.last_name}`.trim() || 'Student Name'
})

const fetchProfile = async () => {
  try {
    loading.value = true
    const response = await api.get('/api/students/profile')
    profile.value = { ...profile.value, ...response.data }
  } catch (err) {
    error.value = 'Failed to load profile'
    console.error('Profile fetch error:', err)
  } finally {
    loading.value = false
  }
}

const handleSubmit = async () => {
  try {
    error.value = ''
    success.value = ''
    saving.value = true
    
    await api.put('/api/students/profile', profile.value)
    
    success.value = 'Profile updated successfully!'
    isEditing.value = false
    
    setTimeout(() => {
      success.value = ''
    }, 3000)
  } catch (err) {
    error.value = err.response?.data?.message || 'Failed to update profile'
  } finally {
    saving.value = false
  }
}

const cancelEdit = () => {
  fetchProfile()
  isEditing.value = false
  error.value = ''
}

onMounted(() => {
  fetchProfile()
})
</script>

<template>
  <div class="student-profile">
    <!-- Loading State -->
    <div v-if="loading" class="loading-container">
      <div class="spinner"></div>
      <p>Loading your profile...</p>
    </div>

    <!-- Profile Content -->
    <div v-else class="profile-container">
      <!-- Header -->
      <div class="profile-header">
        <div class="header-left">
          <div class="avatar">{{ fullName[0] || 'S' }}</div>
          <div class="header-info">
            <h1>{{ fullName }}</h1>
            <p class="email">{{ authStore.user?.email }}</p>
            <span v-if="profile.enrollment_number" class="enrollment">
              {{ profile.enrollment_number }}
            </span>
          </div>
        </div>
        <div class="header-actions">
          <button v-if="!isEditing" @click="isEditing = true" class="btn-edit">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/>
              <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>
            </svg>
            Edit Profile
          </button>
          <button v-else @click="cancelEdit" class="btn-cancel">Cancel</button>
        </div>
      </div>

      <!-- Messages -->
      <div v-if="error" class="message error">{{ error }}</div>
      <div v-if="success" class="message success">{{ success }}</div>

      <!-- Profile Form -->
      <form @submit.prevent="handleSubmit" class="profile-form">
        <!-- Personal Information -->
        <section class="form-section">
          <h2 class="section-title">Personal Information</h2>
          <div class="form-grid">
            <div class="form-group">
              <label>First Name <span class="required">*</span></label>
              <input 
                v-model="profile.first_name" 
                type="text" 
                :disabled="!isEditing"
                required 
              />
            </div>
            <div class="form-group">
              <label>Last Name <span class="required">*</span></label>
              <input 
                v-model="profile.last_name" 
                type="text" 
                :disabled="!isEditing"
                required 
              />
            </div>
            <div class="form-group">
              <label>Phone</label>
              <input 
                v-model="profile.phone" 
                type="tel" 
                :disabled="!isEditing"
              />
            </div>
            <div class="form-group">
              <label>Date of Birth</label>
              <input 
                v-model="profile.date_of_birth" 
                type="date" 
                :disabled="!isEditing"
              />
            </div>
            <div class="form-group">
              <label>Gender</label>
              <select v-model="profile.gender" :disabled="!isEditing">
                <option value="">Select gender</option>
                <option value="Male">Male</option>
                <option value="Female">Female</option>
                <option value="Other">Other</option>
              </select>
            </div>
          </div>
        </section>

        <!-- Academic Information -->
        <section class="form-section">
          <h2 class="section-title">Academic Information</h2>
          <div class="form-grid">
            <div class="form-group">
              <label>Enrollment Number</label>
              <input 
                v-model="profile.enrollment_number" 
                type="text" 
                :disabled="!isEditing"
              />
            </div>
            <div class="form-group">
              <label>Department <span class="required">*</span></label>
              <input 
                v-model="profile.department" 
                type="text" 
                :disabled="!isEditing"
                required 
              />
            </div>
            <div class="form-group">
              <label>Course <span class="required">*</span></label>
              <input 
                v-model="profile.course" 
                type="text" 
                :disabled="!isEditing"
                required 
              />
            </div>
            <div class="form-group">
              <label>Batch Year <span class="required">*</span></label>
              <input 
                v-model="profile.batch_year" 
                type="number" 
                min="2000"
                max="2100"
                :disabled="!isEditing"
                required 
              />
            </div>
            <div class="form-group">
              <label>CGPA</label>
              <input 
                v-model="profile.cgpa" 
                type="number" 
                step="0.01"
                min="0"
                max="10"
                :disabled="!isEditing"
              />
            </div>
          </div>
        </section>

        <!-- Skills & Links -->
        <section class="form-section">
          <h2 class="section-title">Skills & Professional Links</h2>
          <div class="form-group full-width">
            <label>Skills</label>
            <textarea 
              v-model="profile.skills" 
              rows="4" 
              :disabled="!isEditing"
              placeholder="e.g., Python, JavaScript, React, SQL"
            ></textarea>
            <span class="helper-text">Separate skills with commas</span>
          </div>
          <div class="form-grid">
            <div class="form-group">
              <label>LinkedIn URL</label>
              <input 
                v-model="profile.linkedin_url" 
                type="url" 
                :disabled="!isEditing"
                placeholder="https://linkedin.com/in/yourprofile"
              />
            </div>
            <div class="form-group">
              <label>GitHub URL</label>
              <input 
                v-model="profile.github_url" 
                type="url" 
                :disabled="!isEditing"
                placeholder="https://github.com/yourusername"
              />
            </div>
            <div class="form-group full-width">
              <label>Resume URL</label>
              <input 
                v-model="profile.resume_url" 
                type="url" 
                :disabled="!isEditing"
                placeholder="https://drive.google.com/file/..."
              />
            </div>
          </div>
        </section>

        <!-- Submit Button -->
        <div v-if="isEditing" class="form-actions">
          <button type="button" @click="cancelEdit" class="btn-secondary">
            Cancel
          </button>
          <button type="submit" :disabled="saving" class="btn-primary">
            <span v-if="!saving">Save Changes</span>
            <span v-else>Saving...</span>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Crimson+Text:wght@400;600;700&family=DM+Mono:wght@400;500&family=Playfair+Display:wght@700;900&display=swap');

.student-profile {
  min-height: 100vh;
  padding: 0;
  background: #FAF7F2;
  background-image: 
    repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(44, 36, 22, 0.02) 2px, rgba(44, 36, 22, 0.02) 4px),
    radial-gradient(circle at 20% 80%, rgba(217, 119, 6, 0.03) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(217, 119, 6, 0.04) 0%, transparent 50%);
  font-family: 'Crimson Text', serif;
  color: #2C2416;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 400px;
  color: #2C2416;
  font-size: 1.125rem;
  font-family: 'DM Mono', monospace;
}

.spinner {
  width: 3rem;
  height: 3rem;
  border: 3px solid #E5D5C3;
  border-top-color: #D97706;
  border-radius: 50%;
  animation: spin 1.2s cubic-bezier(0.68, -0.55, 0.265, 1.55) infinite;
  margin-bottom: 1.5rem;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.profile-container {
  max-width: 1100px;
  margin: 0 auto;
  padding: 4rem 2rem;
  animation: fadeInUp 0.8s cubic-bezier(0.16, 1, 0.3, 1);
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(40px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.profile-header {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(44, 36, 22, 0.1);
  border-bottom: 3px solid #D97706;
  padding: 3rem 3rem 2rem 3rem;
  margin-bottom: 3rem;
  display: grid;
  grid-template-columns: auto 1fr auto;
  gap: 2rem;
  align-items: start;
  box-shadow: 
    0 1px 3px rgba(44, 36, 22, 0.05),
    0 10px 30px rgba(217, 119, 6, 0.08);
  position: relative;
  overflow: hidden;
}

.profile-header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, transparent, #D97706 50%, transparent);
  opacity: 0.3;
}

.avatar {
  width: 100px;
  height: 100px;
  border-radius: 2px;
  background: #2C2416;
  color: #F5EFE7;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 3rem;
  font-weight: 700;
  font-family: 'Playfair Display', serif;
  text-transform: uppercase;
  box-shadow: 
    4px 4px 0 rgba(217, 119, 6, 0.2),
    0 8px 16px rgba(44, 36, 22, 0.15);
  border: 2px solid rgba(217, 119, 6, 0.3);
  position: relative;
}

.avatar::after {
  content: '';
  position: absolute;
  inset: -2px;
  border: 1px solid rgba(217, 119, 6, 0.1);
  border-radius: 2px;
}

.header-info {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.header-info h1 {
  margin: 0;
  font-size: 2.75rem;
  color: #2C2416;
  font-weight: 700;
  font-family: 'Playfair Display', serif;
  line-height: 1.1;
  letter-spacing: -0.02em;
}

.email {
  margin: 0;
  color: #6B5D4F;
  font-size: 1rem;
  font-family: 'DM Mono', monospace;
  letter-spacing: -0.01em;
}

.enrollment {
  display: inline-block;
  margin-top: 0.25rem;
  padding: 0.35rem 0.85rem;
  background: rgba(217, 119, 6, 0.08);
  border-left: 3px solid #D97706;
  color: #2C2416;
  font-size: 0.85rem;
  font-weight: 500;
  font-family: 'DM Mono', monospace;
  letter-spacing: 0.02em;
  width: fit-content;
}

.header-actions {
  display: flex;
  gap: 0.75rem;
  align-self: start;
}

.btn-edit {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.85rem 1.75rem;
  background: #2C2416;
  color: #F5EFE7;
  border: 2px solid #2C2416;
  font-weight: 600;
  font-size: 0.9rem;
  font-family: 'DM Mono', monospace;
  cursor: pointer;
  transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.btn-edit::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: #D97706;
  transition: left 0.3s ease;
  z-index: -1;
}

.btn-edit:hover {
  color: #FAF7F2;
  border-color: #D97706;
  transform: translateX(3px);
}

.btn-edit:hover::before {
  left: 0;
}

.btn-cancel {
  padding: 0.85rem 1.75rem;
  background: transparent;
  color: #6B5D4F;
  border: 2px solid #E5D5C3;
  font-weight: 600;
  font-size: 0.9rem;
  font-family: 'DM Mono', monospace;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-cancel:hover {
  background: #E5D5C3;
  color: #2C2416;
  border-color: #2C2416;
}

.message {
  padding: 1.25rem 2rem;
  margin-bottom: 2rem;
  font-weight: 500;
  font-family: 'Crimson Text', serif;
  font-size: 1.05rem;
  border-left: 4px solid;
  animation: slideInLeft 0.4s cubic-bezier(0.16, 1, 0.3, 1);
  background: rgba(255, 255, 255, 0.5);
  backdrop-filter: blur(10px);
}

@keyframes slideInLeft {
  from {
    opacity: 0;
    transform: translateX(-30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.message.error {
  border-left-color: #DC2626;
  color: #7F1D1D;
  background: rgba(254, 226, 226, 0.6);
}

.message.success {
  border-left-color: #059669;
  color: #064E3B;
  background: rgba(209, 250, 229, 0.6);
}

.profile-form {
  background: rgba(255, 255, 255, 0.5);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(44, 36, 22, 0.1);
  padding: 3rem;
  box-shadow: 
    0 1px 3px rgba(44, 36, 22, 0.05),
    0 10px 30px rgba(217, 119, 6, 0.06);
}

.form-section {
  margin-bottom: 3.5rem;
  position: relative;
}

.form-section:last-child {
  margin-bottom: 0;
}

.section-title {
  font-size: 1.75rem;
  font-weight: 700;
  color: #2C2416;
  font-family: 'Playfair Display', serif;
  margin: 0 0 0.5rem 0;
  letter-spacing: -0.01em;
}

.section-title::after {
  content: '';
  display: block;
  width: 60px;
  height: 3px;
  background: #D97706;
  margin-top: 0.75rem;
  margin-bottom: 2rem;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 2rem 2.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
}

.form-group.full-width {
  grid-column: 1 / -1;
}

label {
  font-weight: 600;
  color: #2C2416;
  margin-bottom: 0.65rem;
  font-size: 0.95rem;
  font-family: 'DM Mono', monospace;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-size: 0.8rem;
}

.required {
  color: #D97706;
  margin-left: 0.25rem;
}

input,
textarea,
select {
  padding: 0.9rem 1.1rem;
  border: 2px solid #E5D5C3;
  background: rgba(255, 255, 255, 0.8);
  font-size: 1.05rem;
  font-family: 'Crimson Text', serif;
  color: #2C2416;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: inset 0 1px 2px rgba(44, 36, 22, 0.05);
}

input:focus,
textarea:focus,
select:focus {
  outline: none;
  border-color: #D97706;
  background: #FFFFFF;
  box-shadow: 
    inset 0 1px 2px rgba(44, 36, 22, 0.05),
    0 0 0 3px rgba(217, 119, 6, 0.1);
  transform: translateY(-1px);
}

input:disabled,
textarea:disabled,
select:disabled {
  background: rgba(229, 213, 195, 0.2);
  color: #6B5D4F;
  cursor: not-allowed;
  border-color: #E5D5C3;
}

textarea {
  resize: vertical;
  min-height: 120px;
  line-height: 1.6;
}

.helper-text {
  font-size: 0.85rem;
  color: #6B5D4F;
  margin-top: 0.5rem;
  font-style: italic;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  margin-top: 3rem;
  padding-top: 2.5rem;
  border-top: 2px solid rgba(217, 119, 6, 0.2);
}

.btn-primary,
.btn-secondary {
  padding: 1rem 2.5rem;
  font-weight: 600;
  font-size: 0.95rem;
  font-family: 'DM Mono', monospace;
  cursor: pointer;
  border: 2px solid;
  transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.btn-primary {
  background: #2C2416;
  color: #F5EFE7;
  border-color: #2C2416;
}

.btn-primary::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: #D97706;
  transition: left 0.3s ease;
  z-index: -1;
}

.btn-primary:hover:not(:disabled) {
  border-color: #D97706;
  transform: translateX(3px);
}

.btn-primary:hover:not(:disabled)::before {
  left: 0;
}

.btn-primary:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

.btn-secondary {
  background: transparent;
  color: #6B5D4F;
  border-color: #E5D5C3;
}

.btn-secondary:hover {
  background: #E5D5C3;
  color: #2C2416;
  border-color: #2C2416;
}

@media (max-width: 768px) {
  .student-profile {
    padding: 0;
  }

  .profile-container {
    padding: 2rem 1rem;
  }

  .profile-header {
    grid-template-columns: 1fr;
    gap: 1.5rem;
    padding: 2rem 1.5rem;
  }

  .avatar {
    width: 80px;
    height: 80px;
    font-size: 2.5rem;
  }

  .header-info h1 {
    font-size: 2rem;
  }

  .header-actions {
    width: 100%;
  }

  .btn-edit,
  .btn-cancel {
    flex: 1;
    justify-content: center;
  }

  .profile-form {
    padding: 2rem 1.5rem;
  }

  .form-grid {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }

  .form-actions {
    flex-direction: column;
  }

  .btn-primary,
  .btn-secondary {
    width: 100%;
  }

  .section-title {
    font-size: 1.5rem;
  }
}

@media (min-width: 769px) {
  .profile-header {
    animation: slideInFromLeft 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.1s both;
  }

  .profile-form {
    animation: slideInFromLeft 0.8s cubic-bezier(0.16, 1, 0.3, 1) 0.3s both;
  }

  @keyframes slideInFromLeft {
    from {
      opacity: 0;
      transform: translateX(-60px);
    }
    to {
      opacity: 1;
      transform: translateX(0);
    }
  }
}
</style>
