<script setup>
import { ref, computed, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import { useJobStore } from "@/stores/job";
import { useApplicationStore } from "@/stores/application";
import { useAuthStore } from "@/stores/auth";

const route = useRoute();
const router = useRouter();
const jobStore = useJobStore();
const applicationStore = useApplicationStore();
const authStore = useAuthStore();

const jobId = route.params.id;
const applying = ref(false);
const errorMessage = ref("");
const hasApplied = ref(false);
const checkingApplication = ref(false);
const showCoverLetterModal = ref(false);
const coverLetter = ref("");
onMounted(async () => {
  await jobStore.fetchJob(jobId);

  // Check if student has already applied
  if (authStore.userRole === "student") {
    await checkIfApplied();
  }
});

const checkIfApplied = async () => {
  try {
    checkingApplication.value = true;
    await applicationStore.fetchApplications();
    // Check if any application matches this job
    hasApplied.value = applicationStore.applications.some(
      (app) => app.job_id === parseInt(jobId),
    );
  } catch (err) {
    console.error("Error checking application status:", err);
  } finally {
    checkingApplication.value = false;
  }
};

const isOwnJob = computed(() => {
  return (
    authStore.userRole === "company" &&
    authStore.user?.profile?.id === jobStore.currentJob?.company_id
  );
});

const openApplyModal = () => {
  if (!authStore.isAuthenticated) {
    alert("Please login to apply for this job");
    router.push("/login");
    return;
  }

  if (authStore.userRole !== "student") {
    alert("Only students can apply for jobs");
    return;
  }

  showCoverLetterModal.value = true;
};

const closeApplyModal = () => {
  showCoverLetterModal.value = false;
  coverLetter.value = "";
};

const handleApply = async () => {
  try {
    applying.value = true;
    errorMessage.value = "";
    await applicationStore.createApplication({
      job_id: parseInt(jobId),
      cover_letter: coverLetter.value || null,
    });
    hasApplied.value = true; // Update local state
    showCoverLetterModal.value = false;
    coverLetter.value = "";
    alert("Application submitted successfully!");
  } catch (err) {
    errorMessage.value =
      err.response?.data?.message || "Failed to submit application";
    console.error("Application error:", err);
  } finally {
    applying.value = false;
  }
};

const handleEdit = () => {
  router.push(`/jobs/${jobId}/edit`);
};

const formatDate = (dateString) => {
  if (!dateString) return "Not specified";
  try {
    const date = new Date(dateString);
    return date.toLocaleDateString("en-US", {
      year: "numeric",
      month: "long",
      day: "numeric",
    });
  } catch (e) {
    return "Not specified";
  }
};
</script>

<template>
  <div class="job-details-page">
    <div v-if="jobStore.loading" class="loading-state">
      <div class="spinner"></div>
      <p>Loading job details...</p>
    </div>

    <div v-else-if="jobStore.currentJob" class="job-container">
      <!-- Header Section -->
      <div class="job-header">
        <div class="header-top">
          <button @click="router.push('/jobs')" class="back-btn">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path
                d="M12 4l-8 6 8 6"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
              />
            </svg>
            Back to Jobs
          </button>
        </div>

        <div class="company-header-row">
          <div class="company-logo">
            {{
              jobStore.currentJob.company?.name?.charAt(0).toUpperCase() || "C"
            }}
          </div>
          <div class="title-section">
            <h1 class="job-title">{{ jobStore.currentJob.title }}</h1>
            <p class="company-name">
              {{ jobStore.currentJob.company?.name || "Company Name" }}
            </p>
          </div>
        </div>

        <div class="job-meta">
          <span class="meta-item">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path
                d="M8 14c3.5 0 6-2.5 6-6s-2.5-6-6-6-6 2.5-6 6 2.5 6 6 6z"
                stroke="currentColor"
                stroke-width="1.5"
              />
            </svg>
            {{ jobStore.currentJob.location || "Remote" }}
          </span>
          <span class="meta-item">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path
                d="M8 1v14M11 4H6.5a2.5 2.5 0 000 5H9.5a2.5 2.5 0 010 5H5"
                stroke="currentColor"
                stroke-width="1.5"
              />
            </svg>
            {{ jobStore.currentJob.job_type || "Full-time" }}
          </span>
          <span class="meta-item">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path
                d="M2 5h12M5 2v3m6-3v3M2 6h12v8H2V6z"
                stroke="currentColor"
                stroke-width="1.5"
              />
            </svg>
            Posted: {{ formatDate(jobStore.currentJob.created_at) }}
          </span>
        </div>
      </div>

      <!-- Content Section -->
      <div class="job-content">
        <section class="content-section">
          <h2>Description</h2>
          <p class="section-text">{{ jobStore.currentJob.description }}</p>
        </section>

        <section
          class="content-section"
          v-if="jobStore.currentJob.requirements"
        >
          <h2>Requirements</h2>
          <p class="section-text">{{ jobStore.currentJob.requirements }}</p>
        </section>

        <section
          class="content-section"
          v-if="jobStore.currentJob.responsibilities"
        >
          <h2>Responsibilities</h2>
          <p class="section-text">{{ jobStore.currentJob.responsibilities }}</p>
        </section>

        <!-- Eligibility Criteria -->
        <section
          class="content-section eligibility-section"
          v-if="
            jobStore.currentJob.min_cgpa ||
            jobStore.currentJob.eligible_courses ||
            jobStore.currentJob.eligible_departments ||
            jobStore.currentJob.eligible_batch_years
          "
        >
          <h2>Eligibility Criteria</h2>
          <div class="eligibility-grid">
            <div class="eligibility-item" v-if="jobStore.currentJob.min_cgpa">
              <span class="eligibility-label">Minimum CGPA</span>
              <span class="eligibility-value">{{
                jobStore.currentJob.min_cgpa
              }}</span>
            </div>
            <div
              class="eligibility-item"
              v-if="jobStore.currentJob.eligible_courses"
            >
              <span class="eligibility-label">Eligible Courses</span>
              <span class="eligibility-value">{{
                jobStore.currentJob.eligible_courses
              }}</span>
            </div>
            <div
              class="eligibility-item"
              v-if="jobStore.currentJob.eligible_departments"
            >
              <span class="eligibility-label">Eligible Departments</span>
              <span class="eligibility-value">{{
                jobStore.currentJob.eligible_departments
              }}</span>
            </div>
            <div
              class="eligibility-item"
              v-if="jobStore.currentJob.eligible_batch_years"
            >
              <span class="eligibility-label">Eligible Batch Years</span>
              <span class="eligibility-value">{{
                jobStore.currentJob.eligible_batch_years
              }}</span>
            </div>
          </div>
        </section>

        <!-- Additional Info -->
        <section class="content-section info-grid">
          <div class="info-card" v-if="jobStore.currentJob.work_mode">
            <span class="info-label">Work Mode</span>
            <span class="info-value">{{ jobStore.currentJob.work_mode }}</span>
          </div>
          <div
            class="info-card"
            v-if="
              jobStore.currentJob.salary_min || jobStore.currentJob.salary_max
            "
          >
            <span class="info-label">Salary Range</span>
            <span class="info-value">
              {{ jobStore.currentJob.currency || "INR" }}
              {{
                jobStore.currentJob.salary_min?.toLocaleString() ||
                "Not disclosed"
              }}
              <template v-if="jobStore.currentJob.salary_max">
                - {{ jobStore.currentJob.salary_max.toLocaleString() }}
              </template>
            </span>
          </div>
          <div class="info-card" v-if="jobStore.currentJob.total_positions">
            <span class="info-label">Positions</span>
            <span class="info-value">{{
              jobStore.currentJob.total_positions
            }}</span>
          </div>
          <div
            class="info-card"
            v-if="jobStore.currentJob.application_deadline"
          >
            <span class="info-label">Deadline</span>
            <span class="info-value">{{
              formatDate(jobStore.currentJob.application_deadline)
            }}</span>
          </div>
        </section>
      </div>

      <!-- Error Message -->
      <div v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </div>

      <!-- Apply Button (for students) -->
      <div
        v-if="authStore.userRole === 'student' && !checkingApplication"
        class="apply-section"
      >
        <!-- Already Applied State -->
        <div v-if="hasApplied" class="applied-state">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
            <path
              d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
          <span>You have already applied to this job</span>
          <RouterLink to="/applications" class="btn-track">
            Track Application
          </RouterLink>
        </div>

        <!-- Apply Button -->
        <button
          v-else
          @click="openApplyModal"
          class="btn-apply"
          :disabled="applying"
        >
          <svg
            v-if="!applying"
            width="20"
            height="20"
            viewBox="0 0 20 20"
            fill="none"
          >
            <path
              d="M10 4v12m-6-6h12"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
            />
          </svg>
          <div v-if="applying" class="spinner-small"></div>
          {{ applying ? "Submitting..." : "Apply Now" }}
        </button>
      </div>

      <!-- Loading applications check -->
      <div
        v-if="authStore.userRole === 'student' && checkingApplication"
        class="apply-section"
      >
        <div class="checking-state">
          <div class="spinner-small"></div>
          <span>Checking application status...</span>
        </div>
      </div>

      <!-- Edit Button (for companies viewing their own jobs) -->
      <div v-if="isOwnJob" class="apply-section">
        <button @click="handleEdit" class="btn-edit">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path
              d="M13.5 6.5l-8 8V17h2.5l8-8m-2.5-2.5l1.5-1.5c.4-.4 1-.4 1.4 0l1.1 1.1c.4.4.4 1 0 1.4L16 8.5m-2.5-2.5l2.5 2.5"
              stroke="currentColor"
              stroke-width="1.5"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
          <span>Edit Job</span>
        </button>
      </div>
    </div>

    <div v-else class="error-state">
      <h2>Job not found</h2>
      <p>The job you're looking for doesn't exist or has been removed.</p>
      <button @click="router.push('/jobs')" class="btn-secondary">
        Browse Jobs
      </button>
    </div>
  </div>

  <!-- Cover Letter Modal -->
  <Teleport to="body">
    <div
      v-if="showCoverLetterModal"
      class="modal-overlay"
      @click="closeApplyModal"
    >
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2>Apply for {{ jobStore.currentJob?.title }}</h2>
          <button @click="closeApplyModal" class="btn-close">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path
                d="M18 6L6 18M6 6l12 12"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
              />
            </svg>
          </button>
        </div>

        <div class="modal-body">
          <p class="modal-description">
            Tell us why you're a great fit for this position. A well-written
            cover letter can make you stand out!
          </p>

          <div class="form-group">
            <label for="coverLetter">
              Cover Letter
              <span class="optional">(Optional)</span>
            </label>
            <textarea
              id="coverLetter"
              v-model="coverLetter"
              rows="8"
              placeholder="Dear Hiring Manager,&#10;&#10;I am excited to apply for this position because..."
              :disabled="applying"
            ></textarea>
            <div class="char-count">{{ coverLetter.length }} characters</div>
          </div>

          <div v-if="errorMessage" class="error-message">
            {{ errorMessage }}
          </div>
        </div>

        <div class="modal-footer">
          <button
            @click="closeApplyModal"
            class="btn-secondary"
            :disabled="applying"
          >
            Cancel
          </button>
          <button @click="handleApply" class="btn-primary" :disabled="applying">
            <div v-if="applying" class="spinner-small"></div>
            <span v-else>Submit Application</span>
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.job-details-page {
  min-height: 100vh;
  background: var(--color-gray-100);
  padding: var(--space-2xl) var(--space-xl);
}

.loading-state,
.error-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 60vh;
  text-align: center;
}

.spinner {
  width: 50px;
  height: 50px;
  border: 3px solid var(--color-gray-200);
  border-top-color: var(--color-electric);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin-bottom: var(--space-lg);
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

.loading-state p,
.error-state p {
  color: var(--color-gray-600);
  font-size: 0.95rem;
}

.error-state h2 {
  color: var(--color-ink);
  margin-bottom: var(--space-md);
  font-size: 1.5rem;
}

/* Job Container */
.job-container {
  max-width: 900px;
  margin: 0 auto;
  animation: fadeInUp 0.6s ease-out;
}

/* Header Section */
.job-header {
  background: white;
  padding: var(--space-3xl);
  border-radius: 8px;
  border: 3px solid var(--color-ink);
  margin-bottom: var(--space-xl);
  box-shadow:
    8px 8px 0 var(--color-gray-200),
    8px 8px 0 3px var(--color-ink);
  position: relative;
}

.job-header::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 6px;
  background: linear-gradient(
    90deg,
    var(--color-electric) 0%,
    var(--color-electric) 33%,
    var(--color-amber) 33%,
    var(--color-amber) 66%,
    var(--color-electric) 66%,
    var(--color-electric) 100%
  );
  border-radius: 5px 5px 0 0;
}

.header-top {
  margin-bottom: var(--space-xl);
}

.back-btn {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-sm) var(--space-md);
  background: transparent;
  color: var(--color-gray-600);
  border: none;
  font-size: 0.875rem;
  font-weight: 600;
  cursor: pointer;
  transition: all var(--transition-fast);
  border-radius: 6px;
}

.back-btn:hover {
  color: var(--color-electric);
  background: var(--color-gray-100);
}

.company-header-row {
  display: flex;
  align-items: flex-start;
  gap: var(--space-lg);
  margin-bottom: var(--space-lg);
}

.company-logo {
  width: 72px;
  height: 72px;
  border-radius: 4px;
  background: var(--color-navy);
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2rem;
  font-weight: 700;
  color: white;
  flex-shrink: 0;
  text-transform: uppercase;
  font-family: var(--font-display);

  /* Brutalist asymmetric borders */
  box-shadow:
    5px 0 0 0 var(--color-electric),
    0 5px 0 0 var(--color-electric);

  /* Subtle repeating dot pattern background */
  background-image: radial-gradient(
    circle at 2px 2px,
    rgba(255, 255, 255, 0.08) 1px,
    transparent 1px
  );
  background-size: 8px 8px;
  background-color: var(--color-navy);

  /* Letter styling */
  letter-spacing: 0;
  text-shadow: 2px 2px 0 rgba(0, 0, 0, 0.2);
}

.title-section {
  flex: 1;
  min-width: 0;
}

.job-title {
  font-size: clamp(2rem, 4vw, 2.75rem);
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
  font-weight: 400;
  line-height: 1.15;
  font-family: var(--font-display);
  letter-spacing: -0.025em;
}

.company-name {
  font-size: 1.05rem;
  color: var(--color-electric);
  font-weight: 700;
  margin: 0;
  font-family: var(--font-mono);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.job-meta {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-xl);
  padding-top: var(--space-xl);
  margin-top: var(--space-xl);
  border-top: 2px solid var(--color-gray-200);
}

.meta-item {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  font-size: 0.9rem;
  color: var(--color-slate);
  font-weight: 500;
  font-family: var(--font-body);
  padding: var(--space-sm) var(--space-md);
  background: var(--color-gray-100);
  border-radius: 4px;
  border: 1px solid var(--color-gray-300);
}

.meta-item svg {
  color: var(--color-electric);
  flex-shrink: 0;
}

/* Content Section */
.job-content {
  background: white;
  padding: var(--space-3xl);
  border-radius: 8px;
  border: 3px solid var(--color-ink);
  margin-bottom: var(--space-xl);
  box-shadow:
    8px 8px 0 var(--color-gray-200),
    8px 8px 0 3px var(--color-ink);
}

.content-section {
  margin-bottom: var(--space-3xl);
  position: relative;
}

.content-section:last-child {
  margin-bottom: 0;
}

.content-section h2 {
  font-size: clamp(1.75rem, 3vw, 2.25rem);
  color: var(--color-ink);
  margin-bottom: var(--space-lg);
  font-weight: 400;
  font-family: var(--font-display);
  letter-spacing: -0.02em;
  position: relative;
  padding-left: var(--space-lg);
  line-height: 1.1;
}

.content-section h2::before {
  content: "";
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 5px;
  background: var(--color-electric);
  border-radius: 2px;
}

.content-section h2::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -12px;
  width: 48px;
  height: 3px;
  background: var(--color-amber);
  border-radius: 2px;
}

.section-text {
  font-size: 1.05rem;
  color: var(--color-slate);
  line-height: 1.8;
  white-space: pre-wrap;
  font-family: var(--font-body);
  font-weight: 400;
  letter-spacing: 0.01em;
  padding-left: var(--space-lg);
  max-width: 75ch;
}

/* Info Grid */
.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: var(--space-lg);
  padding-top: var(--space-2xl);
  margin-top: var(--space-2xl);
  border-top: 3px solid var(--color-gray-200);
  padding-left: 0;
}

.info-card {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
  padding: var(--space-lg);
  background: var(--color-cream);
  border: 2px solid var(--color-gray-300);
  border-radius: 4px;
  position: relative;
  transition: all var(--transition-base);
}

.info-card::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 4px;
  background: linear-gradient(
    90deg,
    var(--color-electric) 0%,
    var(--color-amber) 100%
  );
  border-radius: 4px 4px 0 0;
}

.info-card:hover {
  transform: translateY(-2px);
  border-color: var(--color-electric);
  box-shadow: var(--shadow-md);
}

.info-label {
  font-size: 0.7rem;
  color: var(--color-gray-600);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  font-weight: 700;
  font-family: var(--font-mono);
}

.info-value {
  font-size: 1.05rem;
  color: var(--color-ink);
  font-weight: 600;
  font-family: var(--font-body);
  line-height: 1.4;
}

/* Error Message */
.error-message {
  background: var(--color-cream);
  color: var(--color-error);
  padding: var(--space-lg) var(--space-xl);
  border-radius: 4px;
  margin-bottom: var(--space-lg);
  font-size: 0.95rem;
  font-weight: 600;
  border: 3px solid var(--color-error);
  text-align: center;
  font-family: var(--font-body);
  box-shadow: 4px 4px 0 rgba(255, 59, 48, 0.1);
}

/* Apply Section */
.apply-section {
  position: sticky;
  bottom: var(--space-xl);
  z-index: 10;
}

.btn-apply,
.btn-secondary {
  width: 100%;
  padding: var(--space-lg) var(--space-xl);
  font-size: 1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all var(--transition-base);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
}

.btn-apply {
  background: var(--color-electric);
  color: white;
  border: 3px solid var(--color-ink);
  border-radius: 6px;
  font-family: var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  box-shadow:
    6px 6px 0 var(--color-gray-300),
    6px 6px 0 3px var(--color-ink);
  position: relative;
  overflow: hidden;
}

.btn-apply::before {
  content: "";
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    90deg,
    transparent,
    rgba(255, 255, 255, 0.2),
    transparent
  );
  transition: left 0.5s ease;
}

.btn-apply:hover:not(:disabled)::before {
  left: 100%;
}

.btn-apply:hover:not(:disabled) {
  transform: translate(-2px, -2px);
  box-shadow:
    8px 8px 0 var(--color-gray-300),
    8px 8px 0 3px var(--color-ink);
}

.btn-apply:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

.btn-edit {
  width: 100%;
  padding: var(--space-lg) var(--space-xl);
  font-size: 1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all var(--transition-base);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
  background: var(--color-amber);
  color: white;
  border: 3px solid var(--color-ink);
  border-radius: 6px;
  font-family: var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  box-shadow:
    6px 6px 0 var(--color-gray-300),
    6px 6px 0 3px var(--color-ink);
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
  background: linear-gradient(
    90deg,
    transparent,
    rgba(255, 255, 255, 0.2),
    transparent
  );
  transition: left 0.5s ease;
}

.btn-edit:hover::before {
  left: 100%;
}

.btn-edit:hover {
  transform: translate(-2px, -2px);
  box-shadow:
    8px 8px 0 var(--color-gray-300),
    8px 8px 0 3px var(--color-ink);
}

.btn-secondary {
  background: white;
  color: var(--color-ink);
  border: 3px solid var(--color-ink);
  border-radius: 6px;
  font-family: var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  box-shadow:
    4px 4px 0 var(--color-gray-200),
    4px 4px 0 3px var(--color-ink);
}

.btn-secondary:hover {
  transform: translate(-1px, -1px);
  box-shadow:
    5px 5px 0 var(--color-gray-200),
    5px 5px 0 3px var(--color-ink);
  color: var(--color-electric);
}

/* Applied State */
.applied-state {
  width: 100%;
  padding: var(--space-xl);
  background: var(--color-cream);
  border: 3px solid var(--color-success);
  border-radius: 6px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-md);
  text-align: center;
}

.applied-state svg {
  width: 48px;
  height: 48px;
  color: var(--color-success);
}

.applied-state span {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--color-ink);
  font-family: var(--font-body);
}

.btn-track {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: var(--space-md) var(--space-xl);
  background: var(--color-success);
  color: white;
  font-weight: 700;
  border-radius: 6px;
  border: 3px solid var(--color-ink);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  transition: all var(--transition-base);
  box-shadow:
    4px 4px 0 var(--color-gray-300),
    4px 4px 0 3px var(--color-ink);
}

.btn-track:hover {
  transform: translate(-1px, -1px);
  box-shadow:
    5px 5px 0 var(--color-gray-300),
    5px 5px 0 3px var(--color-ink);
}

/* Checking State */
.checking-state {
  width: 100%;
  padding: var(--space-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-md);
  color: var(--color-gray-600);
  font-size: 1rem;
}

/* Eligibility Section */
.eligibility-section {
  background: linear-gradient(
    135deg,
    rgba(0, 102, 255, 0.03),
    rgba(217, 119, 6, 0.03)
  );
  border: 3px solid var(--color-electric);
  border-left-width: 6px;
  padding: var(--space-2xl);
  margin-top: var(--space-2xl);
}

.eligibility-section h2 {
  color: var(--color-electric);
  margin-bottom: var(--space-xl);
}

.eligibility-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: var(--space-lg);
}

.eligibility-item {
  display: flex;
  flex-direction: column;
  gap: var(--space-xs);
  padding: var(--space-lg);
  background: white;
  border: 2px solid var(--color-gray-200);
  border-radius: 4px;
}

.eligibility-label {
  font-size: 0.7rem;
  color: var(--color-gray-600);
  text-transform: uppercase;
  letter-spacing: 0.1em;
  font-weight: 700;
  font-family: var(--font-mono);
}

.eligibility-value {
  font-size: 1rem;
  color: var(--color-ink);
  font-weight: 600;
  font-family: var(--font-body);
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(44, 36, 22, 0.7);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: var(--space-lg);
  animation: fadeIn 0.2s ease-out;
}

.modal-content {
  background: var(--color-paper);
  border: 3px solid var(--color-ink);
  border-radius: 8px;
  max-width: 600px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 12px 12px 0 rgba(44, 36, 22, 0.1);
  animation: slideUp 0.3s ease-out;
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-xl);
  border-bottom: 2px solid var(--color-gray-200);
}

.modal-header h2 {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--color-ink);
  font-family: var(--font-heading);
  margin: 0;
}

.btn-close {
  background: none;
  border: none;
  padding: var(--space-sm);
  cursor: pointer;
  color: var(--color-gray-600);
  transition: all var(--transition-fast);
  border-radius: 4px;
}

.btn-close:hover {
  background: var(--color-gray-100);
  color: var(--color-error);
}

.modal-body {
  padding: var(--space-xl);
}

.modal-description {
  color: var(--color-gray-700);
  margin-bottom: var(--space-xl);
  line-height: 1.6;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

.form-group label {
  font-weight: 600;
  color: var(--color-ink);
  font-size: 0.95rem;
}

.optional {
  font-weight: 400;
  color: var(--color-gray-500);
  font-size: 0.85rem;
}

.form-group textarea {
  padding: var(--space-md);
  border: 2px solid var(--color-gray-300);
  border-radius: 4px;
  font-family: var(--font-body);
  font-size: 0.95rem;
  resize: vertical;
  transition: all var(--transition-base);
}

.form-group textarea:focus {
  outline: none;
  border-color: var(--color-electric);
  box-shadow: 0 0 0 3px rgba(0, 102, 255, 0.1);
}

.form-group textarea:disabled {
  background: var(--color-gray-100);
  cursor: not-allowed;
}

.char-count {
  font-size: 0.8rem;
  color: var(--color-gray-500);
  text-align: right;
  font-family: var(--font-mono);
}

.modal-footer {
  display: flex;
  gap: var(--space-md);
  padding: var(--space-xl);
  border-top: 2px solid var(--color-gray-200);
}

.modal-footer .btn-secondary,
.modal-footer .btn-primary {
  flex: 1;
  padding: var(--space-md) var(--space-xl);
  font-weight: 700;
  border-radius: 4px;
  transition: all var(--transition-base);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
}

.modal-footer .btn-secondary {
  background: white;
  border: 2px solid var(--color-gray-300);
  color: var(--color-ink);
}

.modal-footer .btn-secondary:hover:not(:disabled) {
  border-color: var(--color-ink);
}

.modal-footer .btn-primary {
  background: var(--color-electric);
  border: 2px solid var(--color-electric);
  color: white;
}

.modal-footer .btn-primary:hover:not(:disabled) {
  background: var(--color-electric-hover);
  transform: translateY(-1px);
}

.modal-footer button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Animations */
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

/* Responsive */
@media (max-width: 768px) {
  .job-details-page {
    padding: var(--space-xl) var(--space-md);
  }

  .job-header,
  .job-content {
    padding: var(--space-xl) var(--space-lg);
  }

  .job-title {
    font-size: 1.5rem;
  }

  .job-meta {
    flex-direction: column;
    gap: var(--space-md);
  }

  .info-grid {
    grid-template-columns: 1fr;
  }

  .apply-section {
    bottom: var(--space-md);
  }
}
</style>
