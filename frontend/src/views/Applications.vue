<script setup>
import { ref, onMounted, computed } from "vue";
import { useApplicationStore } from "@/stores/application";
import { useAuthStore } from "@/stores/auth";
import { APPLICATION_STATUS } from "@/utils/constants";

const applicationStore = useApplicationStore();
const authStore = useAuthStore();
const selectedStatus = ref("all");
const isCompany = computed(() => authStore.userRole === "company");
const showNotesModal = ref(false);
const selectedApplication = ref(null);
const selectedNewStatus = ref("");
const companyNotes = ref("");
const updating = ref(false);

onMounted(async () => {
  if (isCompany.value) {
    await applicationStore.fetchCompanyApplications();
  } else {
    await applicationStore.fetchApplications();
  }
});

const filteredApplications = computed(() => {
  if (selectedStatus.value === "all") {
    return applicationStore.applications;
  }
  return applicationStore.applications.filter(
    (app) => app.status === selectedStatus.value,
  );
});

const formatDate = (dateString) => {
  if (!dateString) return "N/A";
  try {
    const date = new Date(dateString);
    if (isNaN(date.getTime())) return "N/A";
    return date.toLocaleDateString("en-US", {
      month: "short",
      day: "numeric",
      year: "numeric",
    });
  } catch (e) {
    return "N/A";
  }
};

const openNotesModal = (application, status) => {
  selectedApplication.value = application;
  selectedNewStatus.value = status;
  companyNotes.value = application.company_notes || "";
  showNotesModal.value = true;
};

const closeNotesModal = () => {
  showNotesModal.value = false;
  selectedApplication.value = null;
  selectedNewStatus.value = "";
  companyNotes.value = "";
};

const updateStatus = async () => {
  if (!selectedApplication.value) return;

  try {
    updating.value = true;
    await applicationStore.updateApplicationStatus(
      selectedApplication.value.id,
      selectedNewStatus.value,
      companyNotes.value,
    );
    closeNotesModal();
  } catch (error) {
    console.error("Failed to update application status:", error);
    alert("Failed to update application status. Please try again.");
  } finally {
    updating.value = false;
  }
};
</script>

<template>
  <div class="applications-page">
    <div class="page-container">
      <!-- Header -->
      <header class="page-header">
        <div>
          <h1>{{ isCompany ? "Applications Received" : "My Applications" }}</h1>
          <p class="header-subtitle">
            {{
              isCompany
                ? "Review and manage candidate applications"
                : "Track all your job applications in one place"
            }}
          </p>
        </div>
      </header>

      <!-- Filter Tabs -->
      <div class="filter-section">
        <button
          @click="selectedStatus = 'all'"
          :class="['filter-tab', { active: selectedStatus === 'all' }]"
        >
          All
          <span class="count">{{
            applicationStore.applications?.length || 0
          }}</span>
        </button>
        <button
          @click="selectedStatus = 'pending'"
          :class="['filter-tab', { active: selectedStatus === 'pending' }]"
        >
          Pending
        </button>
        <button
          @click="selectedStatus = 'reviewed'"
          :class="['filter-tab', { active: selectedStatus === 'reviewed' }]"
        >
          Reviewed
        </button>
        <button
          @click="selectedStatus = 'shortlisted'"
          :class="['filter-tab', { active: selectedStatus === 'shortlisted' }]"
        >
          Shortlisted
        </button>
        <button
          @click="selectedStatus = 'accepted'"
          :class="['filter-tab', { active: selectedStatus === 'accepted' }]"
        >
          Accepted
        </button>
        <button
          @click="selectedStatus = 'rejected'"
          :class="['filter-tab', { active: selectedStatus === 'rejected' }]"
        >
          Rejected
        </button>
      </div>

      <!-- Loading State -->
      <div v-if="applicationStore.loading" class="loading-state">
        <div class="spinner-large"></div>
        <p>Loading your applications...</p>
      </div>

      <!-- Empty State -->
      <div v-else-if="filteredApplications.length === 0" class="empty-state">
        <svg width="80" height="80" viewBox="0 0 80 80" fill="none">
          <path
            d="M20 30h40M20 40h40M20 50h30"
            stroke="currentColor"
            stroke-width="2"
            stroke-linecap="round"
            stroke-dasharray="4 4"
          />
          <rect
            x="15"
            y="20"
            width="50"
            height="45"
            rx="4"
            stroke="currentColor"
            stroke-width="2"
          />
        </svg>
        <h3>No applications found</h3>
        <p v-if="isCompany && selectedStatus !== 'all'">
          No {{ selectedStatus }} applications yet.
        </p>
        <p v-else-if="isCompany">
          No applications received yet. Post a job to start receiving
          applications.
        </p>
        <p v-else-if="selectedStatus !== 'all'">
          You don't have any {{ selectedStatus }} applications yet.
        </p>
        <p v-else>
          You haven't applied to any jobs yet. Start exploring opportunities!
        </p>
        <RouterLink
          :to="isCompany ? '/jobs/new' : '/jobs'"
          class="btn-primary-small"
        >
          {{ isCompany ? "Post a Job" : "Browse Jobs" }}
        </RouterLink>
      </div>

      <!-- Applications List -->
      <div v-else class="applications-list">
        <article
          v-for="(app, index) in filteredApplications"
          :key="app.id"
          class="application-card"
          :style="{ animationDelay: `${index * 0.05}s` }"
        >
          <div class="app-header">
            <div class="company-logo-app">
              {{
                isCompany
                  ? (app.student?.first_name?.charAt(0) || "S") +
                    (app.student?.last_name?.charAt(0) || "")
                  : app.job?.company?.name?.charAt(0).toUpperCase() || "C"
              }}
            </div>
            <div class="app-header-content">
              <h3 class="app-title">
                {{
                  isCompany
                    ? `${app.student?.first_name || "Student"} ${app.student?.last_name || ""}`
                    : app.job?.title || "Job Title Not Available"
                }}
              </h3>
              <p class="app-company">
                {{
                  isCompany
                    ? `Applied to ${app.job?.title || "Job"}`
                    : app.job?.company?.name || "Company Not Available"
                }}
              </p>
            </div>
            <span :class="['status-badge', `status-${app.status}`]">
              {{ app.status }}
            </span>
          </div>

          <div class="app-content">
            <div class="app-meta">
              <span class="meta-item">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                  <rect
                    x="3"
                    y="4"
                    width="10"
                    height="10"
                    rx="2"
                    stroke="currentColor"
                    stroke-width="1.5"
                  />
                  <path
                    d="M3 7h10M6 2v4m4-4v4"
                    stroke="currentColor"
                    stroke-width="1.5"
                    stroke-linecap="round"
                  />
                </svg>
                Applied {{ formatDate(app.applied_date || app.created_at) }}
              </span>
              <template v-if="isCompany">
                <span class="meta-item" v-if="app.student?.department">
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path
                      d="M8 2l6 3v5c0 3-6 5-6 5s-6-2-6-5V5l6-3z"
                      stroke="currentColor"
                      stroke-width="1.5"
                    />
                  </svg>
                  {{ app.student.department }}
                </span>
                <span class="meta-item" v-if="app.student?.course">
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path
                      d="M2 3h12v10H2V3zm3 0v10M5 6h7M5 9h7"
                      stroke="currentColor"
                      stroke-width="1.5"
                    />
                  </svg>
                  {{ app.student.course }}
                </span>
                <span class="meta-item" v-if="app.student?.graduation_year">
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path
                      d="M8 2L2 5l6 3 6-3-6-3zM2 11l6 3 6-3"
                      stroke="currentColor"
                      stroke-width="1.5"
                      stroke-linecap="round"
                    />
                  </svg>
                  Graduating {{ app.student.graduation_year }}
                </span>
              </template>
              <template v-else>
                <span class="meta-item" v-if="app.job?.location">
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path
                      d="M14 7c0 4-6 7-6 7S2 11 2 7c0-3 2.5-5 6-5s6 2 6 5z"
                      stroke="currentColor"
                      stroke-width="1.5"
                    />
                    <circle
                      cx="8"
                      cy="7"
                      r="2"
                      stroke="currentColor"
                      stroke-width="1.5"
                    />
                  </svg>
                  {{ app.job.location }}
                </span>
                <span class="meta-item" v-if="app.job?.job_type">
                  <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path
                      d="M3 6h10M5 3v3m6-3v3M3 7h10v7H3V7z"
                      stroke="currentColor"
                      stroke-width="1.5"
                    />
                  </svg>
                  {{ app.job.job_type }}
                </span>
              </template>
            </div>
          </div>

          <div class="app-actions">
            <RouterLink
              v-if="!isCompany"
              :to="`/jobs/${app.job_id}`"
              class="btn-action"
            >
              <span>View Job</span>
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                <path
                  d="M6 3l5 5-5 5"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </RouterLink>
            <div v-else class="company-actions">
              <button
                @click="openNotesModal(app, 'shortlisted')"
                class="btn-action btn-shortlist"
                :disabled="app.status === 'shortlisted'"
              >
                Shortlist
              </button>
              <button
                @click="openNotesModal(app, 'accepted')"
                class="btn-action btn-accept"
                :disabled="app.status === 'accepted'"
              >
                Accept
              </button>
              <button
                @click="openNotesModal(app, 'rejected')"
                class="btn-action btn-reject"
                :disabled="app.status === 'rejected'"
              >
                Reject
              </button>
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>

  <!-- Company Notes Modal -->
  <Teleport to="body">
    <div v-if="showNotesModal" class="modal-overlay" @click="closeNotesModal">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <div>
            <h2>Update Application Status</h2>
            <p class="modal-subtitle">
              {{ selectedApplication?.student?.first_name }}
              {{ selectedApplication?.student?.last_name }} →
              {{ selectedApplication?.job?.title }}
            </p>
          </div>
          <button @click="closeNotesModal" class="btn-close">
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
          <div class="status-info">
            <span class="status-label">New Status:</span>
            <span :class="['status-badge', `status-${selectedNewStatus}`]">
              {{ selectedNewStatus }}
            </span>
          </div>

          <div class="form-group">
            <label for="companyNotes">
              Notes
              <span class="optional">(Optional)</span>
            </label>
            <textarea
              id="companyNotes"
              v-model="companyNotes"
              rows="6"
              placeholder="Add notes about this candidate or application..."
              :disabled="updating"
            ></textarea>
            <div class="helper-text">
              These notes are private and visible only to your company
            </div>
          </div>
        </div>

        <div class="modal-footer">
          <button
            @click="closeNotesModal"
            class="btn-secondary"
            :disabled="updating"
          >
            Cancel
          </button>
          <button
            @click="updateStatus"
            class="btn-primary"
            :disabled="updating"
          >
            <div v-if="updating" class="spinner-small"></div>
            <span v-else>Update Status</span>
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.applications-page {
  min-height: 100vh;
  background: var(--color-gray-100);
  padding: var(--space-2xl) var(--space-xl);
}

.page-container {
  max-width: 1200px;
  margin: 0 auto;
}

/* Header */
.page-header {
  margin-bottom: var(--space-2xl);
  animation: fadeInUp 0.6s ease-out;
}

.page-header h1 {
  font-size: clamp(2rem, 4vw, 3rem);
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
}

.header-subtitle {
  font-size: 1.15rem;
  color: var(--color-gray-600);
  margin: 0;
}

/* Filter Section */
.filter-section {
  display: flex;
  gap: var(--space-sm);
  flex-wrap: wrap;
  margin-bottom: var(--space-2xl);
  padding: var(--space-lg);
  background: white;
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  animation: fadeInUp 0.6s ease-out 0.1s;
  animation-fill-mode: both;
}

.filter-tab {
  padding: var(--space-sm) var(--space-lg);
  background: var(--color-gray-100);
  color: var(--color-gray-600);
  font-weight: 600;
  font-size: 0.9rem;
  border-radius: 8px;
  transition: all var(--transition-fast);
  display: flex;
  align-items: center;
  gap: var(--space-xs);
}

.filter-tab:hover {
  background: var(--color-gray-200);
  color: var(--color-ink);
}

.filter-tab.active {
  background: var(--color-ink);
  color: var(--color-paper);
}

.count {
  padding: 2px 8px;
  background: rgba(0, 0, 0, 0.1);
  border-radius: 12px;
  font-size: 0.8rem;
  font-family: var(--font-mono);
}

.filter-tab.active .count {
  background: rgba(255, 255, 255, 0.2);
}

/* Loading State */
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-3xl) var(--space-xl);
  text-align: center;
}

.spinner-large {
  width: 48px;
  height: 48px;
  border: 4px solid var(--color-gray-200);
  border-top-color: var(--color-electric);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin-bottom: var(--space-lg);
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.loading-state p {
  color: var(--color-gray-600);
  font-size: 1.1rem;
}

/* Empty State */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-3xl) var(--space-xl);
  text-align: center;
  background: white;
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
}

.empty-state svg {
  color: var(--color-gray-300);
  margin-bottom: var(--space-xl);
}

.empty-state h3 {
  font-size: 1.5rem;
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
}

.empty-state p {
  color: var(--color-gray-600);
  margin: 0 auto var(--space-xl);
  max-width: 40ch;
}

.btn-primary-small {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-xl);
  background: var(--color-electric);
  color: white;
  font-weight: 700;
  border-radius: 8px;
  transition: all var(--transition-base);
}

.btn-primary-small:hover {
  background: var(--color-electric-hover);
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

/* Applications List */
.applications-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-lg);
}

.application-card {
  background: white;
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  padding: var(--space-xl);
  display: flex;
  flex-direction: column;
  gap: var(--space-lg);
  transition: all var(--transition-base);
  opacity: 0;
  animation: fadeInUp 0.6s ease-out forwards;
}

.application-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
  border-color: var(--color-electric);
}

.app-header {
  display: flex;
  align-items: center;
  gap: var(--space-lg);
  padding-bottom: var(--space-md);
  border-bottom: 2px solid var(--color-gray-200);
}

.company-logo-app {
  width: 56px;
  height: 56px;
  border-radius: 4px;
  background: var(--color-navy);
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  font-weight: 700;
  color: white;
  flex-shrink: 0;
  text-transform: uppercase;
  font-family: var(--font-display);

  /* Brutalist asymmetric borders */
  box-shadow:
    4px 0 0 0 var(--color-electric),
    0 4px 0 0 var(--color-electric);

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

.app-header-content {
  flex: 1;
  min-width: 0;
}

.app-header-content .app-title {
  font-size: 1.35rem;
  color: var(--color-ink);
  margin-bottom: var(--space-xs);
  font-weight: 700;
}

.app-header-content .app-company {
  font-weight: 600;
  color: var(--color-electric);
  margin: 0;
  font-size: 0.95rem;
}

.status-badge {
  font-family: var(--font-mono);
  font-size: 0.75rem;
  padding: 4px 10px;
  border-radius: 6px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.status-badge.status-pending {
  background: rgba(255, 204, 0, 0.15);
  color: var(--color-warning);
}

.status-badge.status-reviewed {
  background: rgba(0, 102, 255, 0.15);
  color: var(--color-electric);
}

.status-badge.status-shortlisted {
  background: rgba(0, 102, 255, 0.15);
  color: var(--color-electric);
}

.status-badge.status-accepted {
  background: rgba(52, 199, 89, 0.15);
  color: var(--color-success);
}

.status-badge.status-rejected {
  background: rgba(255, 59, 48, 0.15);
  color: var(--color-error);
}

.app-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
}

.app-meta {
  display: flex;
  gap: var(--space-xl);
  flex-wrap: wrap;
  padding: var(--space-md) 0;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  font-size: 0.9rem;
  color: var(--color-slate);
  font-weight: 500;
  padding: var(--space-sm) var(--space-md);
  background: var(--color-gray-100);
  border-radius: 4px;
  border: 1px solid var(--color-gray-300);
}

.meta-item svg {
  color: var(--color-electric);
  flex-shrink: 0;
}

.app-actions {
  display: flex;
  gap: var(--space-sm);
  padding-top: var(--space-md);
  border-top: 2px solid var(--color-gray-200);
}

.btn-action {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-xl);
  background: var(--color-ink);
  color: var(--color-paper);
  font-weight: 700;
  border-radius: 6px;
  transition: all var(--transition-base);
  border: 2px solid var(--color-ink);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-size: 0.9rem;
}

.btn-action:hover {
  background: var(--color-electric);
  border-color: var(--color-electric);
  transform: translateY(-1px);
  box-shadow: var(--shadow-md);
}

.btn-action svg {
  transition: transform var(--transition-fast);
}

.btn-action:hover svg {
  transform: translateX(2px);
}

/* Company Actions */
.company-actions {
  display: flex;
  gap: var(--space-sm);
  flex-wrap: wrap;
}

.company-actions .btn-action {
  flex: 1;
  min-width: 100px;
  padding: var(--space-sm) var(--space-lg);
  font-size: 0.8rem;
  font-weight: 600;
  border-radius: 4px;
  border-width: 2px;
  text-transform: none;
  letter-spacing: 0.02em;
}

.btn-shortlist {
  background: white;
  border-color: var(--color-electric);
  color: var(--color-electric);
}

.btn-shortlist:hover:not(:disabled) {
  background: rgba(0, 102, 255, 0.05);
  border-color: var(--color-electric-hover);
  color: var(--color-electric-hover);
}

.btn-accept {
  background: white;
  border-color: var(--color-success);
  color: var(--color-success);
}

.btn-accept:hover:not(:disabled) {
  background: rgba(52, 199, 89, 0.05);
  border-color: #2ea76b;
  color: #2ea76b;
}

.btn-reject {
  background: white;
  border-color: var(--color-gray-300);
  color: var(--color-gray-600);
}

.btn-reject:hover:not(:disabled) {
  background: rgba(255, 59, 48, 0.05);
  border-color: var(--color-error);
  color: var(--color-error);
}

.btn-action:disabled {
  opacity: 0.4;
  cursor: not-allowed;
  transform: none;
  background: var(--color-gray-100);
  border-color: var(--color-gray-200);
  color: var(--color-gray-400);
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
  background: white;
  border: 2px solid var(--color-gray-300);
  border-radius: 8px;
  max-width: 550px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: var(--shadow-lg);
  animation: slideUp 0.3s ease-out;
}

.modal-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  padding: var(--space-xl);
  border-bottom: 2px solid var(--color-gray-200);
}

.modal-header h2 {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--color-ink);
  margin: 0 0 var(--space-xs) 0;
}

.modal-subtitle {
  font-size: 0.9rem;
  color: var(--color-gray-600);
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
  flex-shrink: 0;
}

.btn-close:hover {
  background: var(--color-gray-100);
  color: var(--color-error);
}

.modal-body {
  padding: var(--space-xl);
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.status-info {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-md);
  background: var(--color-gray-100);
  border-radius: 6px;
}

.status-label {
  font-weight: 600;
  color: var(--color-gray-700);
  font-size: 0.9rem;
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

.helper-text {
  font-size: 0.8rem;
  color: var(--color-gray-500);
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
  border: 2px solid;
}

.modal-footer .btn-secondary {
  background: white;
  border-color: var(--color-gray-300);
  color: var(--color-ink);
}

.modal-footer .btn-secondary:hover:not(:disabled) {
  border-color: var(--color-ink);
}

.modal-footer .btn-primary {
  background: var(--color-electric);
  border-color: var(--color-electric);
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

.spinner-small {
  width: 16px;
  height: 16px;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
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

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

/* Responsive */
@media (max-width: 768px) {
  .applications-page {
    padding: var(--space-xl) var(--space-lg);
  }

  .application-card {
    padding: var(--space-lg);
  }

  .app-header {
    flex-wrap: wrap;
  }

  .company-logo-app {
    width: 48px;
    height: 48px;
    font-size: 1.25rem;
  }

  .app-header-content .app-title {
    font-size: 1.15rem;
  }

  .status-badge {
    order: 3;
    width: 100%;
    text-align: center;
  }

  .app-meta {
    gap: var(--space-md);
  }

  .meta-item {
    font-size: 0.85rem;
    padding: var(--space-xs) var(--space-sm);
  }

  .filter-section {
    overflow-x: auto;
    flex-wrap: nowrap;
    -webkit-overflow-scrolling: touch;
  }

  .filter-tab {
    flex-shrink: 0;
  }
}
</style>
