<script setup>
import { ref, onMounted } from "vue";
import { useAuthStore } from "@/stores/auth";
import api from "@/services/api";

const authStore = useAuthStore();
const loading = ref(true);
const saving = ref(false);
const error = ref("");
const success = ref("");
const isEditing = ref(false);

const profile = ref({
  name: "",
  description: "",
  industry: "",
  website: "",
  logo_url: "",
  contact_person: "",
  contact_email: "",
  contact_phone: "",
  address: "",
  city: "",
  state: "",
  country: "",
  is_verified: false,
});

const fetchProfile = async () => {
  try {
    loading.value = true;
    const response = await api.get("/api/companies/profile");
    profile.value = { ...profile.value, ...response.data };
  } catch (err) {
    error.value = "Failed to load profile";
    console.error("Profile fetch error:", err);
  } finally {
    loading.value = false;
  }
};

const handleSubmit = async () => {
  try {
    error.value = "";
    success.value = "";
    saving.value = true;

    await api.put("/api/companies/profile", profile.value);

    success.value = "Profile updated successfully!";
    isEditing.value = false;

    setTimeout(() => {
      success.value = "";
    }, 3000);
  } catch (err) {
    error.value = err.response?.data?.message || "Failed to update profile";
  } finally {
    saving.value = false;
  }
};

const cancelEdit = () => {
  fetchProfile();
  isEditing.value = false;
  error.value = "";
};

onMounted(() => {
  fetchProfile();
});
</script>

<template>
  <div class="company-profile">
    <!-- Loading State -->
    <div v-if="loading" class="loading-container">
      <div class="spinner"></div>
      <p>Loading company profile...</p>
    </div>

    <!-- Profile Content -->
    <div v-else class="profile-container">
      <!-- Header -->
      <div class="profile-header">
        <div class="header-left">
          <div class="company-logo">
            <img
              v-if="profile.logo_url"
              :src="profile.logo_url"
              :alt="profile.name"
            />
            <div v-else class="logo-placeholder">
              {{ profile.name?.[0] || "C" }}
            </div>
          </div>
          <div class="header-info">
            <h1>{{ profile.name || "Company Name" }}</h1>
            <p class="email">{{ authStore.user?.email }}</p>
            <div class="badges">
              <span v-if="profile.is_verified" class="badge verified">
                <svg
                  width="14"
                  height="14"
                  fill="currentColor"
                  viewBox="0 0 20 20"
                >
                  <path
                    fill-rule="evenodd"
                    d="M6.267 3.455a3.066 3.066 0 001.745-.723 3.066 3.066 0 013.976 0 3.066 3.066 0 001.745.723 3.066 3.066 0 012.812 2.812c.051.643.304 1.254.723 1.745a3.066 3.066 0 010 3.976 3.066 3.066 0 00-.723 1.745 3.066 3.066 0 01-2.812 2.812 3.066 3.066 0 00-1.745.723 3.066 3.066 0 01-3.976 0 3.066 3.066 0 00-1.745-.723 3.066 3.066 0 01-2.812-2.812 3.066 3.066 0 00-.723-1.745 3.066 3.066 0 010-3.976 3.066 3.066 0 00.723-1.745 3.066 3.066 0 012.812-2.812zm7.44 5.252a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                    clip-rule="evenodd"
                  />
                </svg>
                Verified
              </span>
              <span v-else class="badge pending">Pending Verification</span>
              <span v-if="profile.industry" class="badge industry">{{
                profile.industry
              }}</span>
            </div>
          </div>
        </div>
        <div class="header-actions">
          <button v-if="!isEditing" @click="isEditing = true" class="btn-edit">
            <svg
              width="16"
              height="16"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
            >
              <path
                d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"
              />
              <path
                d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"
              />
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
        <!-- Company Information -->
        <section class="form-section">
          <h2 class="section-title">Company Information</h2>
          <div class="form-grid">
            <div class="form-group full-width">
              <label>Company Name <span class="required">*</span></label>
              <input
                v-model="profile.name"
                type="text"
                :disabled="!isEditing"
                required
              />
            </div>
            <div class="form-group full-width">
              <label>Description</label>
              <textarea
                v-model="profile.description"
                rows="4"
                :disabled="!isEditing"
                placeholder="Tell us about your company..."
              ></textarea>
            </div>
            <div class="form-group">
              <label>Industry</label>
              <input
                v-model="profile.industry"
                type="text"
                :disabled="!isEditing"
                placeholder="e.g., Technology, Finance, Healthcare"
              />
            </div>
            <div class="form-group">
              <label>Website</label>
              <input
                v-model="profile.website"
                type="url"
                :disabled="!isEditing"
                placeholder="https://example.com"
              />
            </div>
            <div class="form-group full-width">
              <label>Company Logo URL</label>
              <input
                v-model="profile.logo_url"
                type="url"
                :disabled="!isEditing"
                placeholder="https://example.com/logo.png"
              />
            </div>
          </div>
        </section>

        <!-- Contact Information -->
        <section class="form-section">
          <h2 class="section-title">Contact Information</h2>
          <div class="form-grid">
            <div class="form-group">
              <label>Contact Person</label>
              <input
                v-model="profile.contact_person"
                type="text"
                :disabled="!isEditing"
                placeholder="HR Manager Name"
              />
            </div>
            <div class="form-group">
              <label>Contact Email</label>
              <input
                v-model="profile.contact_email"
                type="email"
                :disabled="!isEditing"
                placeholder="hr@company.com"
              />
            </div>
            <div class="form-group">
              <label>Contact Phone</label>
              <input
                v-model="profile.contact_phone"
                type="tel"
                :disabled="!isEditing"
                placeholder="+91 99999 99999"
              />
            </div>
          </div>
        </section>

        <!-- Location Information -->
        <section class="form-section">
          <h2 class="section-title">Location</h2>
          <div class="form-grid">
            <div class="form-group full-width">
              <label>Address</label>
              <textarea
                v-model="profile.address"
                rows="2"
                :disabled="!isEditing"
                placeholder="Street address, Building name, Floor"
              ></textarea>
            </div>
            <div class="form-group">
              <label>City</label>
              <input
                v-model="profile.city"
                type="text"
                :disabled="!isEditing"
              />
            </div>
            <div class="form-group">
              <label>State</label>
              <input
                v-model="profile.state"
                type="text"
                :disabled="!isEditing"
              />
            </div>
            <div class="form-group">
              <label>Country</label>
              <input
                v-model="profile.country"
                type="text"
                :disabled="!isEditing"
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
@import url("https://fonts.googleapis.com/css2?family=Crimson+Text:wght@400;600;700&family=DM+Mono:wght@400;500&family=Playfair+Display:wght@700;900&display=swap");

.company-profile {
  min-height: 100vh;
  padding: 0;
  background: #faf7f2;
  background-image:
    repeating-linear-gradient(
      0deg,
      transparent,
      transparent 2px,
      rgba(44, 36, 22, 0.02) 2px,
      rgba(44, 36, 22, 0.02) 4px
    ),
    radial-gradient(
      circle at 20% 80%,
      rgba(217, 119, 6, 0.03) 0%,
      transparent 50%
    ),
    radial-gradient(
      circle at 80% 20%,
      rgba(217, 119, 6, 0.04) 0%,
      transparent 50%
    );
  font-family: "Crimson Text", serif;
  color: #2c2416;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 400px;
  color: #2c2416;
  font-size: 1.125rem;
  font-family: "DM Mono", monospace;
}

.spinner {
  width: 3rem;
  height: 3rem;
  border: 3px solid #e5d5c3;
  border-top-color: #d97706;
  border-radius: 50%;
  animation: spin 1.2s cubic-bezier(0.68, -0.55, 0.265, 1.55) infinite;
  margin-bottom: 1.5rem;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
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
  border-bottom: 3px solid #d97706;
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
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, transparent, #d97706 50%, transparent);
  opacity: 0.3;
}

.company-logo {
  width: 100px;
  height: 100px;
  overflow: hidden;
  border-radius: 2px;
  border: 2px solid rgba(217, 119, 6, 0.3);
  position: relative;
  box-shadow:
    4px 4px 0 rgba(217, 119, 6, 0.2),
    0 8px 16px rgba(44, 36, 22, 0.15);
}

.company-logo::after {
  content: "";
  position: absolute;
  inset: -2px;
  border: 1px solid rgba(217, 119, 6, 0.1);
  border-radius: 2px;
}

.company-logo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.logo-placeholder {
  width: 100%;
  height: 100%;
  background: #2c2416;
  color: #f5efe7;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 3rem;
  font-weight: 700;
  font-family: "Playfair Display", serif;
  text-transform: uppercase;
}

.header-info {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.header-info h1 {
  margin: 0;
  font-size: 2.75rem;
  color: #2c2416;
  font-weight: 700;
  font-family: "Playfair Display", serif;
  line-height: 1.1;
  letter-spacing: -0.02em;
}

.email {
  margin: 0;
  color: #6b5d4f;
  font-size: 1rem;
  font-family: "DM Mono", monospace;
  letter-spacing: -0.01em;
}

.badges {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
  margin-top: 0.5rem;
}

.badge {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.35rem 0.85rem;
  font-size: 0.8rem;
  font-weight: 500;
  font-family: "DM Mono", monospace;
  border: 1px solid;
  position: relative;
}

.badge.verified {
  background: rgba(5, 150, 105, 0.08);
  color: #064e3b;
  border-color: #059669;
  border-left-width: 3px;
}

.badge.pending {
  background: rgba(217, 119, 6, 0.08);
  color: #92400e;
  border-color: #d97706;
  border-left-width: 3px;
}

.badge.industry {
  background: rgba(44, 36, 22, 0.05);
  color: #2c2416;
  border-color: #6b5d4f;
  border-left-width: 3px;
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
  background: #2c2416;
  color: #f5efe7;
  border: 2px solid #2c2416;
  font-weight: 600;
  font-size: 0.9rem;
  font-family: "DM Mono", monospace;
  cursor: pointer;
  transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.btn-edit::before {
  content: "";
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: #d97706;
  transition: left 0.3s ease;
  z-index: -1;
}

.btn-edit:hover {
  color: #faf7f2;
  border-color: #d97706;
  transform: translateX(3px);
}

.btn-edit:hover::before {
  left: 0;
}

.btn-cancel {
  padding: 0.85rem 1.75rem;
  background: transparent;
  color: #6b5d4f;
  border: 2px solid #e5d5c3;
  font-weight: 600;
  font-size: 0.9rem;
  font-family: "DM Mono", monospace;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-cancel:hover {
  background: #e5d5c3;
  color: #2c2416;
  border-color: #2c2416;
}

.message {
  padding: 1.25rem 2rem;
  margin-bottom: 2rem;
  font-weight: 500;
  font-family: "Crimson Text", serif;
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
  border-left-color: #dc2626;
  color: #7f1d1d;
  background: rgba(254, 226, 226, 0.6);
}

.message.success {
  border-left-color: #059669;
  color: #064e3b;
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
  color: #2c2416;
  font-family: "Playfair Display", serif;
  margin: 0 0 0.5rem 0;
  letter-spacing: -0.01em;
}

.section-title::after {
  content: "";
  display: block;
  width: 60px;
  height: 3px;
  background: #d97706;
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
  color: #2c2416;
  margin-bottom: 0.65rem;
  font-size: 0.95rem;
  font-family: "DM Mono", monospace;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-size: 0.8rem;
}

.required {
  color: #d97706;
  margin-left: 0.25rem;
}

input,
textarea,
select {
  padding: 0.9rem 1.1rem;
  border: 2px solid #e5d5c3;
  background: rgba(255, 255, 255, 0.8);
  font-size: 1.05rem;
  font-family: "Crimson Text", serif;
  color: #2c2416;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: inset 0 1px 2px rgba(44, 36, 22, 0.05);
}

input:focus,
textarea:focus,
select:focus {
  outline: none;
  border-color: #d97706;
  background: #ffffff;
  box-shadow:
    inset 0 1px 2px rgba(44, 36, 22, 0.05),
    0 0 0 3px rgba(217, 119, 6, 0.1);
  transform: translateY(-1px);
}

input:disabled,
textarea:disabled,
select:disabled {
  background: rgba(229, 213, 195, 0.2);
  color: #6b5d4f;
  cursor: not-allowed;
  border-color: #e5d5c3;
}

input::placeholder,
textarea::placeholder {
  color: #6b5d4f;
  opacity: 0.6;
}

textarea {
  resize: vertical;
  min-height: 120px;
  line-height: 1.6;
}

.helper-text {
  font-size: 0.85rem;
  color: #6b5d4f;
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
  font-family: "DM Mono", monospace;
  cursor: pointer;
  border: 2px solid;
  transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.btn-primary {
  background: #2c2416;
  color: #f5efe7;
  border-color: #2c2416;
}

.btn-primary::before {
  content: "";
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: #d97706;
  transition: left 0.3s ease;
  z-index: -1;
}

.btn-primary:hover:not(:disabled) {
  border-color: #d97706;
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
  color: #6b5d4f;
  border-color: #e5d5c3;
}

.btn-secondary:hover {
  background: #e5d5c3;
  color: #2c2416;
  border-color: #2c2416;
}

@media (max-width: 768px) {
  .company-profile {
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

  .company-logo {
    width: 80px;
    height: 80px;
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
