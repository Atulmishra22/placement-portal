<script setup>
import { ref, onMounted, computed } from "vue";
import { RouterLink } from "vue-router";
import { useJobStore } from "@/stores/job";
import { useAuthStore } from "@/stores/auth";

const jobStore = useJobStore();
const authStore = useAuthStore();
const searchQuery = ref("");
const selectedType = ref("all");

onMounted(async () => {
  await jobStore.fetchJobs();
});

const filteredJobs = computed(() => {
  let jobs = jobStore.jobs || [];

  // If user is a company, show only their own jobs
  if (authStore.userRole === "company" && authStore.user?.profile?.id) {
    jobs = jobs.filter((job) => job.company_id === authStore.user.profile.id);
  }

  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase();
    jobs = jobs.filter(
      (job) =>
        job.title?.toLowerCase().includes(query) ||
        job.company?.name?.toLowerCase().includes(query) ||
        job.location?.toLowerCase().includes(query),
    );
  }

  if (selectedType.value !== "all") {
    jobs = jobs.filter((job) => job.job_type === selectedType.value);
  }

  return jobs;
});

const formatDate = (dateString) => {
  if (!dateString) return "Just posted";

  try {
    const date = new Date(dateString);
    if (isNaN(date.getTime())) return "Just posted";

    return date.toLocaleDateString("en-US", { month: "short", day: "numeric" });
  } catch (e) {
    return "Just posted";
  }
};
</script>

<template>
  <div class="jobs-page">
    <div class="page-container">
      <!-- Header -->
      <header class="page-header">
        <div class="header-content">
          <div>
            <h1>
              {{
                authStore.userRole === "company"
                  ? "My Job Postings"
                  : "Discover Opportunities"
              }}
            </h1>
            <p class="header-subtitle">
              {{ filteredJobs.length || 0 }}
              {{
                authStore.userRole === "company"
                  ? "job postings"
                  : "positions available"
              }}
            </p>
          </div>
          <RouterLink
            v-if="authStore.userRole === 'company'"
            to="/jobs/new"
            class="btn-create"
          >
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path
                d="M10 4v12m-6-6h12"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
              />
            </svg>
            <span>Post Job</span>
          </RouterLink>
        </div>
      </header>

      <!-- Search & Filters -->
      <div class="filters-section">
        <div class="search-box">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path
              d="M18 18l-4-4m1-5a6 6 0 11-12 0 6 6 0 0112 0z"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
            />
          </svg>
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search jobs, companies, locations..."
            class="search-input"
          />
        </div>

        <div class="filter-tabs">
          <button
            @click="selectedType = 'all'"
            :class="['filter-tab', { active: selectedType === 'all' }]"
          >
            All Jobs
          </button>
          <button
            @click="selectedType = 'full-time'"
            :class="['filter-tab', { active: selectedType === 'full-time' }]"
          >
            Full Time
          </button>
          <button
            @click="selectedType = 'part-time'"
            :class="['filter-tab', { active: selectedType === 'part-time' }]"
          >
            Part Time
          </button>
          <button
            @click="selectedType = 'internship'"
            :class="['filter-tab', { active: selectedType === 'internship' }]"
          >
            Internship
          </button>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="jobStore.loading" class="loading-state">
        <div class="spinner-large"></div>
        <p>Loading opportunities...</p>
      </div>

      <!-- Empty State -->
      <div v-else-if="filteredJobs.length === 0" class="empty-state">
        <svg width="80" height="80" viewBox="0 0 80 80" fill="none">
          <rect
            x="20"
            y="25"
            width="40"
            height="40"
            rx="4"
            stroke="currentColor"
            stroke-width="2"
            stroke-dasharray="4 4"
          />
          <path
            d="M30 25v-5a5 5 0 0110 0v5m10 30H30"
            stroke="currentColor"
            stroke-width="2"
          />
        </svg>
        <h3>No jobs found</h3>
        <p v-if="searchQuery">
          We couldn't find any jobs matching "{{ searchQuery }}". Try adjusting
          your search.
        </p>
        <p v-else>No jobs are currently available. Check back soon!</p>
        <button
          @click="
            searchQuery = '';
            selectedType = 'all';
          "
          class="btn-reset"
        >
          Clear Filters
        </button>
      </div>

      <!-- Jobs Grid -->
      <div v-else class="jobs-grid">
        <article
          v-for="(job, index) in filteredJobs"
          :key="job.id"
          class="job-card"
          :style="{ animationDelay: `${index * 0.05}s` }"
        >
          <div class="job-header">
            <div class="company-logo">
              {{ job.company?.name?.charAt(0).toUpperCase() || "C" }}
            </div>
            <div class="job-meta">
              <span class="job-type">{{ job.job_type || "full-time" }}</span>
              <span class="job-date">
                {{ formatDate(job.created_at) }}
              </span>
            </div>
          </div>

          <div class="job-content">
            <h3 class="job-title">{{ job.title }}</h3>
            <p class="job-company">{{ job.company?.name }}</p>

            <div class="job-details">
              <span class="detail-item">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                  <path
                    d="M8 14c3.5 0 6-2.5 6-6s-2.5-6-6-6-6 2.5-6 6 2.5 6 6 6z"
                    stroke="currentColor"
                    stroke-width="1.5"
                  />
                  <path
                    d="M8 5v3l2 2"
                    stroke="currentColor"
                    stroke-width="1.5"
                    stroke-linecap="round"
                  />
                </svg>
                {{ job.location || "Remote" }}
              </span>
              <span class="detail-item" v-if="job.salary">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                  <path
                    d="M8 1v14M11 4H6.5a2.5 2.5 0 000 5H9.5a2.5 2.5 0 010 5H5"
                    stroke="currentColor"
                    stroke-width="1.5"
                    stroke-linecap="round"
                  />
                </svg>
                {{ job.salary }}
              </span>
            </div>

            <p class="job-description">
              {{ job.description }}
            </p>

            <div class="job-tags" v-if="job.skills">
              <span
                v-for="skill in job.skills.slice(0, 3)"
                :key="skill"
                class="tag"
              >
                {{ skill }}
              </span>
              <span v-if="job.skills.length > 3" class="tag-more">
                +{{ job.skills.length - 3 }}
              </span>
            </div>
          </div>

          <div class="job-footer">
            <RouterLink :to="`/jobs/${job.id}`" class="btn-view">
              <span>View Details</span>
              <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                <path
                  d="M6 3l5 5-5 5"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </RouterLink>
          </div>
        </article>
      </div>
    </div>
  </div>
</template>

<style scoped>
.jobs-page {
  min-height: 100vh;
  background: var(--color-gray-100);
  padding: var(--space-2xl) var(--space-xl);
}

.page-container {
  max-width: 1400px;
  margin: 0 auto;
}

/* Header */
.page-header {
  margin-bottom: var(--space-3xl);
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
  font-size: clamp(2rem, 4vw, 3rem);
  color: var(--color-ink);
  margin-bottom: var(--space-sm);
}

.header-subtitle {
  font-size: 1.15rem;
  color: var(--color-gray-600);
  font-family: var(--font-mono);
  margin: 0;
}

.btn-create {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-xl);
  background: var(--color-electric);
  color: white;
  font-weight: 700;
  border-radius: 8px;
  box-shadow: var(--shadow-brutal);
  transition: all var(--transition-base);
}

.btn-create:hover {
  transform: translate(-2px, -2px);
  box-shadow: 8px 8px 0 rgba(0, 102, 255, 0.15);
}

/* Filters */
.filters-section {
  background: white;
  padding: var(--space-xl);
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  margin-bottom: var(--space-2xl);
  animation: fadeInUp 0.6s ease-out 0.1s;
  animation-fill-mode: both;
}

.search-box {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-md) var(--space-lg);
  background: var(--color-gray-100);
  border-radius: 12px;
  margin-bottom: var(--space-lg);
  transition: all var(--transition-fast);
  border: 2px solid transparent;
}

.search-box:focus-within {
  background: white;
  border-color: var(--color-electric);
  box-shadow: 0 0 0 4px rgba(0, 102, 255, 0.1);
}

.search-box svg {
  color: var(--color-gray-600);
  flex-shrink: 0;
}

.search-input {
  flex: 1;
  border: none;
  background: none;
  font-size: 1rem;
  color: var(--color-ink);
  outline: none;
}

.search-input::placeholder {
  color: var(--color-gray-300);
}

.filter-tabs {
  display: flex;
  gap: var(--space-sm);
  flex-wrap: wrap;
}

.filter-tab {
  padding: var(--space-sm) var(--space-lg);
  background: var(--color-gray-100);
  color: var(--color-gray-600);
  font-weight: 600;
  font-size: 0.9rem;
  border-radius: 8px;
  transition: all var(--transition-fast);
}

.filter-tab:hover {
  background: var(--color-gray-200);
  color: var(--color-ink);
}

.filter-tab.active {
  background: var(--color-ink);
  color: var(--color-paper);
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

.btn-reset {
  padding: var(--space-md) var(--space-xl);
  background: var(--color-ink);
  color: white;
  font-weight: 600;
  border-radius: 8px;
  transition: all var(--transition-base);
}

.btn-reset:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

/* Jobs Grid */
.jobs-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
  gap: var(--space-xl);
}

.job-card {
  background: white;
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  padding: var(--space-xl);
  transition: all var(--transition-base);
  display: flex;
  flex-direction: column;
  opacity: 0;
  animation: fadeInUp 0.6s ease-out forwards;
}

.job-card:hover {
  transform: translateY(-6px);
  box-shadow: var(--shadow-lg);
  border-color: var(--color-electric);
}

.job-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: var(--space-lg);
}

.company-logo {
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

  transition: all var(--transition-base);
}

.company-logo:hover {
  box-shadow:
    6px 0 0 0 var(--color-electric),
    0 6px 0 0 var(--color-electric);
  transform: translate(-2px, -2px);
}

.job-meta {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: var(--space-xs);
}

.job-type {
  font-family: var(--font-mono);
  font-size: 0.75rem;
  padding: 4px 8px;
  background: var(--color-gray-100);
  color: var(--color-gray-600);
  border-radius: 4px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-weight: 600;
}

.job-date {
  font-size: 0.85rem;
  color: var(--color-gray-600);
}

.job-content {
  flex: 1;
  margin-bottom: var(--space-lg);
}

.job-title {
  font-size: 1.5rem;
  color: var(--color-ink);
  margin-bottom: var(--space-xs);
  line-height: 1.3;
}

.job-company {
  font-weight: 600;
  color: var(--color-gray-600);
  margin-bottom: var(--space-md);
}

.job-details {
  display: flex;
  gap: var(--space-lg);
  margin-bottom: var(--space-md);
  flex-wrap: wrap;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 0.9rem;
  color: var(--color-gray-600);
}

.detail-item svg {
  color: var(--color-gray-600);
  flex-shrink: 0;
}

.job-description {
  color: var(--color-gray-600);
  line-height: 1.6;
  margin-bottom: var(--space-lg);
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.job-tags {
  display: flex;
  gap: var(--space-sm);
  flex-wrap: wrap;
}

.tag {
  padding: 6px 12px;
  background: var(--color-gray-100);
  color: var(--color-gray-600);
  font-size: 0.85rem;
  border-radius: 6px;
  font-weight: 500;
}

.tag-more {
  padding: 6px 12px;
  background: var(--color-ink);
  color: var(--color-paper);
  font-size: 0.85rem;
  border-radius: 6px;
  font-weight: 600;
}

.job-footer {
  padding-top: var(--space-lg);
  border-top: 1px solid var(--color-gray-200);
}

.btn-view {
  display: inline-flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-lg);
  background: var(--color-ink);
  color: var(--color-paper);
  font-weight: 700;
  border-radius: 8px;
  transition: all var(--transition-fast);
  width: 100%;
  justify-content: center;
}

.btn-view:hover {
  background: var(--color-electric);
  transform: translateX(2px);
}

.btn-view svg {
  transition: transform var(--transition-fast);
}

.btn-view:hover svg {
  transform: translateX(4px);
}

/* Responsive */
@media (max-width: 768px) {
  .jobs-page {
    padding: var(--space-xl) var(--space-lg);
  }

  .jobs-grid {
    grid-template-columns: 1fr;
  }

  .header-content {
    flex-direction: column;
  }

  .btn-create {
    width: 100%;
    justify-content: center;
  }
}
</style>
