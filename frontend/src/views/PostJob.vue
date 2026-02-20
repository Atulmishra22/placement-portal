<script setup>
import { ref, computed, onMounted } from "vue";
import { useRouter, useRoute } from "vue-router";
import { useAuthStore } from "@/stores/auth";
import { useJobStore } from "@/stores/job";
import { EMPLOYMENT_TYPES, WORK_MODES } from "@/utils/constants";

const router = useRouter();
const route = useRoute();
const authStore = useAuthStore();
const jobStore = useJobStore();

const loading = ref(false);
const error = ref("");
const success = ref("");
const isEditMode = computed(() => !!route.params.id);
const jobId = route.params.id;

const jobData = ref({
  title: "",
  description: "",
  requirements: "",
  responsibilities: "",
  job_type: "full-time",
  location: "",
  work_mode: "on-site",
  salary_min: "",
  salary_max: "",
  currency: "INR",
  min_cgpa: "",
  eligible_courses: "",
  eligible_departments: "",
  eligible_batch_years: "",
  total_positions: "",
  application_deadline: "",
});

onMounted(async () => {
  // Redirect non-company users
  if (authStore.user?.role !== "company") {
    router.push("/dashboard");
    return;
  }

  // Load job data if editing
  if (isEditMode.value) {
    try {
      await jobStore.fetchJob(jobId);
      const job = jobStore.currentJob;

      // Check if the company owns this job
      if (job.company_id !== authStore.user.profile.id) {
        error.value = "You don't have permission to edit this job";
        setTimeout(() => router.push("/jobs"), 2000);
        return;
      }

      // Populate form with existing job data
      jobData.value = {
        title: job.title || "",
        description: job.description || "",
        requirements: job.requirements || "",
        responsibilities: job.responsibilities || "",
        job_type: job.job_type || "full-time",
        location: job.location || "",
        work_mode: job.work_mode || "on-site",
        salary_min: job.salary_min || "",
        salary_max: job.salary_max || "",
        currency: job.currency || "INR",
        min_cgpa: job.min_cgpa || "",
        eligible_courses: job.eligible_courses || "",
        eligible_departments: job.eligible_departments || "",
        eligible_batch_years: job.eligible_batch_years || "",
        total_positions: job.total_positions || "",
        application_deadline: job.application_deadline
          ? job.application_deadline.split("T")[0]
          : "",
      };
    } catch (err) {
      error.value = "Failed to load job data";
      console.error(err);
    }
  }
});

const handleSubmit = async () => {
  try {
    error.value = "";
    success.value = "";
    loading.value = true;

    // Validation
    if (!jobData.value.title || !jobData.value.description) {
      error.value = "Title and description are required";
      return;
    }

    // Prepare data
    const payload = {
      title: jobData.value.title,
      description: jobData.value.description,
      requirements: jobData.value.requirements || null,
      responsibilities: jobData.value.responsibilities || null,
      job_type: jobData.value.job_type,
      location: jobData.value.location || null,
      work_mode: jobData.value.work_mode,
      salary_min: jobData.value.salary_min
        ? parseFloat(jobData.value.salary_min)
        : null,
      salary_max: jobData.value.salary_max
        ? parseFloat(jobData.value.salary_max)
        : null,
      currency: jobData.value.currency,
      min_cgpa: jobData.value.min_cgpa
        ? parseFloat(jobData.value.min_cgpa)
        : null,
      eligible_courses: jobData.value.eligible_courses || null,
      eligible_departments: jobData.value.eligible_departments || null,
      eligible_batch_years: jobData.value.eligible_batch_years || null,
      total_positions: jobData.value.total_positions
        ? parseInt(jobData.value.total_positions)
        : null,
      application_deadline: jobData.value.application_deadline || null,
    };

    if (isEditMode.value) {
      await jobStore.updateJob(jobId, payload);
      success.value = "Job updated successfully!";
    } else {
      await jobStore.createJob(payload);
      success.value = "Job posted successfully!";
    }

    setTimeout(() => {
      router.push("/jobs");
    }, 1500);
  } catch (err) {
    error.value =
      err.response?.data?.message ||
      `Failed to ${isEditMode.value ? "update" : "post"} job`;
  } finally {
    loading.value = false;
  }
};

const handleCancel = () => {
  router.push("/dashboard");
};
</script>

<template>
  <div class="post-job-page">
    <div class="page-container">
      <!-- Header -->
      <header class="page-header">
        <div class="header-content">
          <div>
            <h1>{{ isEditMode ? "Edit Job" : "Post New Job" }}</h1>
            <p class="header-subtitle">
              {{
                isEditMode
                  ? "Update job opening details"
                  : "Create a new job opening for students"
              }}
            </p>
          </div>
        </div>
      </header>

      <!-- Alert Messages -->
      <div v-if="error" class="alert alert-error">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
          <path
            d="M10 18a8 8 0 100-16 8 8 0 000 16zm0-11v4m0 4h.01"
            stroke="currentColor"
            stroke-width="2"
            stroke-linecap="round"
          />
        </svg>
        {{ error }}
      </div>

      <div v-if="success" class="alert alert-success">
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
          <path
            d="M10 18a8 8 0 100-16 8 8 0 000 16zm-1.5-7.5L10 12l3-3"
            stroke="currentColor"
            stroke-width="2"
            stroke-linecap="round"
          />
        </svg>
        {{ success }}
      </div>

      <!-- Job Form -->
      <form @submit.prevent="handleSubmit" class="job-form">
        <!-- Basic Information -->
        <div class="form-section">
          <h2 class="section-title">Basic Information</h2>

          <div class="form-group">
            <label for="title" class="form-label">Job Title *</label>
            <input
              id="title"
              v-model="jobData.title"
              type="text"
              class="form-input"
              placeholder="e.g. Software Engineer"
              required
            />
          </div>

          <div class="form-row">
            <div class="form-group">
              <label for="job_type" class="form-label">Employment Type *</label>
              <select
                id="job_type"
                v-model="jobData.job_type"
                class="form-select"
                required
              >
                <option value="full-time">Full Time</option>
                <option value="part-time">Part Time</option>
                <option value="internship">Internship</option>
                <option value="contract">Contract</option>
              </select>
            </div>

            <div class="form-group">
              <label for="work_mode" class="form-label">Work Mode *</label>
              <select
                id="work_mode"
                v-model="jobData.work_mode"
                class="form-select"
                required
              >
                <option value="on-site">On-site</option>
                <option value="remote">Remote</option>
                <option value="hybrid">Hybrid</option>
              </select>
            </div>

            <div class="form-group">
              <label for="location" class="form-label">Location</label>
              <input
                id="location"
                v-model="jobData.location"
                type="text"
                class="form-input"
                placeholder="e.g. Mumbai, India"
              />
            </div>
          </div>

          <div class="form-group">
            <label for="description" class="form-label"
              >Job Description *</label
            >
            <textarea
              id="description"
              v-model="jobData.description"
              class="form-textarea"
              rows="6"
              placeholder="Describe the role, company culture, and what makes this position unique..."
              required
            ></textarea>
          </div>

          <div class="form-group">
            <label for="requirements" class="form-label">Requirements</label>
            <textarea
              id="requirements"
              v-model="jobData.requirements"
              class="form-textarea"
              rows="5"
              placeholder="List the required skills, qualifications, and experience..."
            ></textarea>
          </div>

          <div class="form-group">
            <label for="responsibilities" class="form-label"
              >Responsibilities</label
            >
            <textarea
              id="responsibilities"
              v-model="jobData.responsibilities"
              class="form-textarea"
              rows="5"
              placeholder="Outline the key responsibilities and daily activities..."
            ></textarea>
          </div>
        </div>

        <!-- Compensation -->
        <div class="form-section">
          <h2 class="section-title">Compensation</h2>

          <div class="form-row">
            <div class="form-group">
              <label for="salary_min" class="form-label">Minimum Salary</label>
              <input
                id="salary_min"
                v-model="jobData.salary_min"
                type="number"
                class="form-input"
                placeholder="e.g. 500000"
                step="1000"
              />
            </div>

            <div class="form-group">
              <label for="salary_max" class="form-label">Maximum Salary</label>
              <input
                id="salary_max"
                v-model="jobData.salary_max"
                type="number"
                class="form-input"
                placeholder="e.g. 800000"
                step="1000"
              />
            </div>

            <div class="form-group">
              <label for="currency" class="form-label">Currency</label>
              <select
                id="currency"
                v-model="jobData.currency"
                class="form-select"
              >
                <option value="INR">INR (₹)</option>
                <option value="USD">USD ($)</option>
                <option value="EUR">EUR (€)</option>
              </select>
            </div>
          </div>
        </div>

        <!-- Eligibility Criteria -->
        <div class="form-section">
          <h2 class="section-title">Eligibility Criteria</h2>

          <div class="form-row">
            <div class="form-group">
              <label for="min_cgpa" class="form-label">Minimum CGPA</label>
              <input
                id="min_cgpa"
                v-model="jobData.min_cgpa"
                type="number"
                class="form-input"
                placeholder="e.g. 7.0"
                step="0.1"
                min="0"
                max="10"
              />
            </div>

            <div class="form-group">
              <label for="total_positions" class="form-label"
                >Total Positions</label
              >
              <input
                id="total_positions"
                v-model="jobData.total_positions"
                type="number"
                class="form-input"
                placeholder="e.g. 5"
                min="1"
              />
            </div>
          </div>

          <div class="form-group">
            <label for="eligible_courses" class="form-label"
              >Eligible Courses</label
            >
            <input
              id="eligible_courses"
              v-model="jobData.eligible_courses"
              type="text"
              class="form-input"
              placeholder="e.g. B.Tech, M.Tech, MCA"
            />
            <span class="form-help"
              >Comma-separated list of eligible courses</span
            >
          </div>

          <div class="form-group">
            <label for="eligible_departments" class="form-label"
              >Eligible Departments</label
            >
            <input
              id="eligible_departments"
              v-model="jobData.eligible_departments"
              type="text"
              class="form-input"
              placeholder="e.g. Computer Science, IT, Electronics"
            />
            <span class="form-help"
              >Comma-separated list of eligible departments</span
            >
          </div>

          <div class="form-group">
            <label for="eligible_batch_years" class="form-label"
              >Eligible Batch Years</label
            >
            <input
              id="eligible_batch_years"
              v-model="jobData.eligible_batch_years"
              type="text"
              class="form-input"
              placeholder="e.g. 2024, 2025, 2026"
            />
            <span class="form-help">Comma-separated list of batch years</span>
          </div>

          <div class="form-group">
            <label for="application_deadline" class="form-label"
              >Application Deadline</label
            >
            <input
              id="application_deadline"
              v-model="jobData.application_deadline"
              type="date"
              class="form-input"
            />
          </div>
        </div>

        <!-- Form Actions -->
        <div class="form-actions">
          <button
            type="button"
            @click="handleCancel"
            class="btn-secondary"
            :disabled="loading"
          >
            Cancel
          </button>
          <button type="submit" class="btn-primary" :disabled="loading">
            <div v-if="loading" class="spinner-small"></div>
            <span v-else>{{ isEditMode ? "Update Job" : "Post Job" }}</span>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
.post-job-page {
  min-height: 100vh;
  background: var(--color-gray-100);
  padding: var(--space-2xl) var(--space-xl);
}

.page-container {
  max-width: 900px;
  margin: 0 auto;
}

/* Header */
.page-header {
  margin-bottom: var(--space-2xl);
  animation: fadeInUp 0.6s ease-out;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: var(--space-lg);
  flex-wrap: wrap;
}

.page-header h1 {
  font-size: clamp(2rem, 4vw, 2.5rem);
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
}

.header-subtitle {
  font-size: 1.15rem;
  color: var(--color-gray-600);
  font-family: var(--font-mono);
  margin: 0;
}

/* Alerts */
.alert {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-md) var(--space-lg);
  border-radius: 12px;
  margin-bottom: var(--space-lg);
  font-weight: 500;
  animation: fadeInDown 0.4s ease-out;
}

.alert svg {
  flex-shrink: 0;
}

.alert-error {
  background: #fee;
  color: #c33;
  border: 2px solid #fcc;
}

.alert-success {
  background: #efe;
  color: #383;
  border: 2px solid #cfc;
}

/* Form */
.job-form {
  background: white;
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  overflow: hidden;
  animation: fadeInUp 0.6s ease-out 0.1s;
  animation-fill-mode: both;
}

.form-section {
  padding: var(--space-2xl);
  border-bottom: 2px solid var(--color-gray-200);
}

.form-section:last-child {
  border-bottom: none;
}

.section-title {
  font-size: 1.25rem;
  color: var(--color-ink);
  margin-bottom: var(--space-xl);
  font-weight: 700;
}

.form-group {
  margin-bottom: var(--space-xl);
}

.form-group:last-child {
  margin-bottom: 0;
}

.form-label {
  display: block;
  font-weight: 600;
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
  font-size: 0.95rem;
}

.form-input,
.form-select,
.form-textarea {
  width: 100%;
  padding: var(--space-md) var(--space-lg);
  border: 2px solid var(--color-gray-200);
  border-radius: 8px;
  font-size: 1rem;
  color: var(--color-ink);
  transition: all var(--transition-fast);
  font-family: inherit;
}

.form-input:focus,
.form-select:focus,
.form-textarea:focus {
  outline: none;
  border-color: var(--color-electric);
  box-shadow: 0 0 0 4px rgba(0, 102, 255, 0.1);
}

.form-textarea {
  resize: vertical;
  min-height: 100px;
}

.form-help {
  display: block;
  font-size: 0.875rem;
  color: var(--color-gray-600);
  margin-top: var(--space-sm);
}

.form-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: var(--space-lg);
}

/* Form Actions */
.form-actions {
  display: flex;
  gap: var(--space-md);
  justify-content: flex-end;
  padding: var(--space-2xl);
  background: var(--color-gray-50);
}

.btn-primary,
.btn-secondary {
  padding: var(--space-md) var(--space-2xl);
  font-weight: 700;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  transition: all var(--transition-base);
  font-size: 1rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 120px;
}

.btn-primary {
  background: var(--color-electric);
  color: white;
  box-shadow: var(--shadow-brutal);
}

.btn-primary:hover:not(:disabled) {
  transform: translate(-2px, -2px);
  box-shadow: 6px 6px 0 rgba(0, 102, 255, 0.15);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-secondary {
  background: white;
  color: var(--color-ink);
  border: 2px solid var(--color-gray-200);
}

.btn-secondary:hover:not(:disabled) {
  border-color: var(--color-ink);
}

.btn-secondary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.spinner-small {
  width: 20px;
  height: 20px;
  border: 3px solid rgba(255, 255, 255, 0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Responsive */
@media (max-width: 768px) {
  .post-job-page {
    padding: var(--space-xl) var(--space-md);
  }

  .form-section {
    padding: var(--space-xl) var(--space-lg);
  }

  .form-row {
    grid-template-columns: 1fr;
  }

  .form-actions {
    flex-direction: column;
    padding: var(--space-lg);
  }

  .btn-primary,
  .btn-secondary {
    width: 100%;
  }
}
</style>
