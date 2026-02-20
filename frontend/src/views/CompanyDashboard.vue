<script setup>
import { ref, computed, onMounted } from "vue";
import { useRouter, RouterLink } from "vue-router";
import { useAuthStore } from "@/stores/auth";
import api from "@/services/api";

const router = useRouter();
const authStore = useAuthStore();

const loading = ref(true);
const stats = ref({
  postedJobs: 0,
  activeJobs: 0,
  totalApplications: 0,
  pendingApplications: 0,
  isVerified: false,
});
const applications = ref([]);

const recentApplications = computed(() => {
  return [...(applications.value || [])]
    .sort((a, b) => new Date(b.applied_date) - new Date(a.applied_date))
    .slice(0, 5);
});

const formatDate = (dateString) => {
  if (!dateString) return "";
  const date = new Date(dateString);
  const now = new Date();
  const diff = now - date;

  const minutes = Math.floor(diff / 60000);
  const hours = Math.floor(diff / 3600000);
  const days = Math.floor(diff / 86400000);

  if (minutes < 1) return "Just now";
  if (minutes < 60) return `${minutes}m ago`;
  if (hours < 24) return `${hours}h ago`;
  if (days < 7) return `${days}d ago`;

  return date.toLocaleDateString();
};

onMounted(async () => {
  // Redirect non-company users
  if (authStore.user?.role !== "company") {
    router.push("/dashboard");
    return;
  }

  await fetchDashboardData();
});

const fetchDashboardData = async () => {
  try {
    loading.value = true;
    // Fetch company profile to check verification status
    const profileResponse = await api.get("/api/companies/profile");
    stats.value.isVerified = profileResponse.data.is_verified || false;

    // Fetch posted jobs
    const jobsResponse = await api.get("/api/jobs/company");
    stats.value.postedJobs = jobsResponse.data.length || 0;
    stats.value.activeJobs =
      jobsResponse.data.filter((job) => job.status === "active").length || 0;

    // Fetch applications
    try {
      const applicationsResponse = await api.get(
        "/api/applications/company-applications",
      );
      console.log("Applications Response:", applicationsResponse.data);
      applications.value = applicationsResponse.data.applications || [];
      console.log("Applications:", applications.value);
      stats.value.totalApplications = applications.value.length || 0;
      stats.value.pendingApplications =
        applications.value.filter((app) => app.status === "pending").length ||
        0;
    } catch (appErr) {
      console.error("Error fetching applications:", appErr);
      console.error("Error details:", appErr.response?.data);
      // Continue with empty applications instead of failing the whole dashboard
      applications.value = [];
    }
  } catch (err) {
    console.error("Error fetching dashboard data:", err);
  } finally {
    loading.value = false;
  }
};

const handleLogout = async () => {
  await authStore.logout();
  router.push("/login");
};

const getGreeting = () => {
  const hour = new Date().getHours();
  if (hour < 12) return "Good morning";
  if (hour < 18) return "Good afternoon";
  return "Good evening";
};
</script>

<template>
  <div v-if="!authStore.initialized || loading" class="loading-screen">
    <div class="loading-spinner"></div>
    <p>Loading...</p>
  </div>
  <div v-else class="company-dashboard">
    <!-- Sidebar Navigation -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <RouterLink to="/" class="logo">
          <span class="logo-bracket">[</span>
          <span class="logo-text">PP</span>
          <span class="logo-bracket">]</span>
        </RouterLink>
      </div>

      <nav class="nav-menu">
        <div class="nav-section">
          <span class="nav-section-title">Main</span>
          <RouterLink
            to="/dashboard"
            class="nav-item"
            exact-active-class="active"
          >
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path
                d="M3 7l7-5 7 5v10a2 2 0 01-2 2H5a2 2 0 01-2-2V7z"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
            <span>Dashboard</span>
          </RouterLink>
          <RouterLink to="/jobs" class="nav-item">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path
                d="M14 7V5a2 2 0 00-2-2H8a2 2 0 00-2 2v2M5 7h10a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2V9a2 2 0 012-2z"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
            <span>Posted Jobs</span>
          </RouterLink>
          <RouterLink to="/applications" class="nav-item">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path
                d="M9 5H5a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M15 3l2 2-6 6H9v-2l6-6z"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
            <span>Applications</span>
          </RouterLink>
        </div>

        <div class="nav-section">
          <span class="nav-section-title">Profile</span>
          <RouterLink to="/company/profile" class="nav-item">
            <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
              <path
                d="M3 10h14M3 6l7-3 7 3v10a2 2 0 01-2 2H5a2 2 0 01-2-2V6z"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
            <span>Company Profile</span>
          </RouterLink>
        </div>
      </nav>

      <div class="sidebar-footer">
        <div class="user-card">
          <div class="user-avatar">
            {{ authStore.user?.name?.charAt(0).toUpperCase() || "C" }}
          </div>
          <div class="user-info">
            <div class="user-name">{{ authStore.user?.name || "Company" }}</div>
            <div class="user-role">Company</div>
          </div>
        </div>
        <button @click="handleLogout" class="logout-btn">
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path
              d="M13 3h3a2 2 0 012 2v10a2 2 0 01-2 2h-3m-5-3l-5-5m0 0l5-5m-5 5h12"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
          </svg>
          <span>Logout</span>
        </button>
      </div>
    </aside>

    <!-- Main Content -->
    <main class="main-content">
      <div class="content-wrapper">
        <!-- Header -->
        <header class="page-header">
          <div class="header-main">
            <div>
              <h1>
                {{ getGreeting() }},
                {{ authStore.user?.name?.split(" ")[0] || "Company" }}!
              </h1>
              <p class="header-subtitle">
                Manage your job postings and review applications
              </p>
            </div>
            <div class="header-badges">
              <span class="badge-mono">Company</span>
              <span v-if="stats.isVerified" class="badge-verified">
                <svg
                  width="14"
                  height="14"
                  fill="currentColor"
                  viewBox="0 0 20 20"
                >
                  <path
                    fill-rule="evenodd"
                    d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                    clip-rule="evenodd"
                  />
                </svg>
                Verified
              </span>
              <span v-else class="badge-pending">Pending Verification</span>
            </div>
          </div>
        </header>

        <!-- Stats Grid -->
        <div class="stats-grid">
          <div class="stat-card stat-primary">
            <div class="stat-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                <path
                  d="M14 7V5a2 2 0 00-2-2H8a2 2 0 00-2 2v2M5 7h10a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2V9a2 2 0 012-2z"
                  stroke="currentColor"
                  stroke-width="2"
                />
              </svg>
            </div>
            <div class="stat-content">
              <div class="stat-label">Posted Jobs</div>
              <div class="stat-value">{{ stats.postedJobs }}</div>
              <div class="stat-change neutral">
                <span>Total postings</span>
              </div>
            </div>
          </div>

          <div class="stat-card stat-success">
            <div class="stat-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                <path
                  d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </div>
            <div class="stat-content">
              <div class="stat-label">Active Jobs</div>
              <div class="stat-value">{{ stats.activeJobs }}</div>
              <div class="stat-change positive">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                  <path
                    d="M8 12V4m0 0L4 8m4-4l4 4"
                    stroke="currentColor"
                    stroke-width="2"
                    stroke-linecap="round"
                  />
                </svg>
                <span>Currently open</span>
              </div>
            </div>
          </div>

          <div class="stat-card stat-secondary">
            <div class="stat-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                <path
                  d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0z"
                  stroke="currentColor"
                  stroke-width="2"
                />
              </svg>
            </div>
            <div class="stat-content">
              <div class="stat-label">Total Applications</div>
              <div class="stat-value">{{ stats.totalApplications }}</div>
              <div class="stat-change neutral">
                <span>All time</span>
              </div>
            </div>
          </div>

          <div class="stat-card stat-warning">
            <div class="stat-icon">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                <path
                  d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </div>
            <div class="stat-content">
              <div class="stat-label">Pending Review</div>
              <div class="stat-value">{{ stats.pendingApplications }}</div>
              <div class="stat-change neutral">
                <span>Needs attention</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Activity Section -->
        <div class="activity-section">
          <div class="section-header">
            <h2>Recent Applications</h2>
            <RouterLink to="/applications" class="btn-text"
              >View all</RouterLink
            >
          </div>
          <div class="activity-content">
            <div v-if="recentApplications.length === 0" class="empty-state">
              <svg width="80" height="80" viewBox="0 0 80 80" fill="none">
                <circle
                  cx="40"
                  cy="40"
                  r="30"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-dasharray="4 4"
                />
                <path
                  d="M40 30v20m-10-10h20"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
              <h3>No applications yet</h3>
              <p>When students apply to your jobs, you'll see them here</p>
              <RouterLink to="/jobs" class="btn-primary-small"
                >View Posted Jobs</RouterLink
              >
            </div>
            <div v-else class="activity-list">
              <div
                v-for="app in recentApplications"
                :key="app.id"
                class="activity-item"
              >
                <div class="activity-logo">
                  <div class="logo-placeholder">
                    <span
                      >{{ app.student?.first_name?.charAt(0) || "S"
                      }}{{ app.student?.last_name?.charAt(0) || "" }}</span
                    >
                  </div>
                </div>
                <div class="activity-info">
                  <h4>
                    {{ app.student?.first_name || "Student" }}
                    {{ app.student?.last_name || "" }}
                  </h4>
                  <p>Applied to {{ app.job?.title || "Job" }}</p>
                </div>
                <div class="activity-meta">
                  <span :class="['status-badge', `status-${app.status}`]">
                    {{ app.status }}
                  </span>
                  <span class="activity-time">{{
                    formatDate(app.applied_date)
                  }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Quick Actions -->
        <div class="quick-actions">
          <h2>Quick Actions</h2>
          <div class="actions-grid">
            <RouterLink to="/jobs/new" class="action-card">
              <div class="action-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                  <path
                    d="M12 4v16m8-8H4"
                    stroke="currentColor"
                    stroke-width="2"
                    stroke-linecap="round"
                  />
                </svg>
              </div>
              <div class="action-content">
                <h3>Post New Job</h3>
                <p>Create a new job opening</p>
              </div>
              <svg
                class="action-arrow"
                width="20"
                height="20"
                viewBox="0 0 20 20"
                fill="none"
              >
                <path
                  d="M7 3l7 7-7 7"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </RouterLink>

            <RouterLink to="/applications" class="action-card">
              <div class="action-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                  <path
                    d="M9 5H5a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4"
                    stroke="currentColor"
                    stroke-width="2"
                  />
                  <path
                    d="M15 3l2 2-6 6H9v-2l6-6z"
                    stroke="currentColor"
                    stroke-width="2"
                  />
                </svg>
              </div>
              <div class="action-content">
                <h3>View Applications</h3>
                <p>Review candidate submissions</p>
              </div>
              <svg
                class="action-arrow"
                width="20"
                height="20"
                viewBox="0 0 20 20"
                fill="none"
              >
                <path
                  d="M7 3l7 7-7 7"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </RouterLink>

            <RouterLink to="/jobs" class="action-card">
              <div class="action-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                  <path
                    d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
                    stroke="currentColor"
                    stroke-width="2"
                  />
                </svg>
              </div>
              <div class="action-content">
                <h3>Manage Jobs</h3>
                <p>Edit or close job postings</p>
              </div>
              <svg
                class="action-arrow"
                width="20"
                height="20"
                viewBox="0 0 20 20"
                fill="none"
              >
                <path
                  d="M7 3l7 7-7 7"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </RouterLink>

            <RouterLink to="/company/profile" class="action-card">
              <div class="action-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                  <path
                    d="M10 11a4 4 0 100-8 4 4 0 000 8zm0 0c-4 0-7 2-7 5v2h14v-2c0-3-3-5-7-5z"
                    stroke="currentColor"
                    stroke-width="2"
                  />
                </svg>
              </div>
              <div class="action-content">
                <h3>Update Profile</h3>
                <p>Complete company information</p>
              </div>
              <svg
                class="action-arrow"
                width="20"
                height="20"
                viewBox="0 0 20 20"
                fill="none"
              >
                <path
                  d="M7 3l7 7-7 7"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                />
              </svg>
            </RouterLink>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<style scoped>
.loading-screen {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: var(--color-paper);
  color: var(--color-ink);
  font-family: var(--font-mono);
}

.loading-spinner {
  width: 50px;
  height: 50px;
  border: 3px solid var(--color-gray-300);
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

.loading-screen p {
  font-size: 0.9rem;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  opacity: 0.7;
}

.company-dashboard {
  display: flex;
  min-height: 100vh;
  background: var(--color-gray-100);
}

/* Sidebar */
.sidebar {
  width: 280px;
  background: var(--color-ink);
  color: var(--color-paper);
  display: flex;
  flex-direction: column;
  position: fixed;
  height: 100vh;
  overflow-y: auto;
  border-right: 1px solid rgba(255, 255, 255, 0.1);
  z-index: 100;
}

.sidebar-header {
  padding: var(--space-xl);
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.logo {
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 1.5rem;
  color: var(--color-paper);
  letter-spacing: -0.02em;
  display: inline-block;
}

.logo-bracket {
  color: var(--color-electric);
}

.logo:hover {
  color: var(--color-amber);
}

/* Navigation */
.nav-menu {
  flex: 1;
  padding: var(--space-xl) 0;
}

.nav-section {
  margin-bottom: var(--space-xl);
  padding: 0 var(--space-lg);
}

.nav-section-title {
  font-family: var(--font-mono);
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: rgba(250, 248, 245, 0.5);
  margin-bottom: var(--space-sm);
  display: block;
  padding: 0 var(--space-md);
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-md) var(--space-lg);
  color: rgba(250, 248, 245, 0.8);
  border-radius: 8px;
  margin-bottom: var(--space-xs);
  transition: all var(--transition-fast);
  font-weight: 500;
  position: relative;
}

.nav-item:hover {
  background: rgba(255, 255, 255, 0.1);
  color: var(--color-paper);
}

.nav-item.active,
.nav-item.router-link-active {
  background: var(--color-electric);
  color: var(--color-paper);
}

.nav-item svg {
  flex-shrink: 0;
}

/* Sidebar Footer */
.sidebar-footer {
  padding: var(--space-lg);
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.user-card {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-md);
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
  margin-bottom: var(--space-md);
}

.user-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--color-electric);
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 1.1rem;
  color: white;
  flex-shrink: 0;
}

.user-info {
  flex: 1;
  min-width: 0;
}

.user-name {
  font-weight: 600;
  font-size: 0.95rem;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.user-role {
  font-size: 0.8rem;
  color: rgba(250, 248, 245, 0.6);
  text-transform: capitalize;
  font-family: var(--font-mono);
}

.logout-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-sm);
  padding: var(--space-md) var(--space-lg);
  background: rgba(255, 107, 53, 0.15);
  color: var(--color-amber);
  border-radius: 8px;
  font-weight: 600;
  transition: all var(--transition-fast);
}

.logout-btn:hover {
  background: var(--color-amber);
  color: var(--color-ink);
}

/* Main Content */
.main-content {
  flex: 1;
  margin-left: 280px;
  min-height: 100vh;
}

.content-wrapper {
  max-width: 1400px;
  margin: 0 auto;
  padding: var(--space-2xl) var(--space-xl);
}

/* Page Header */
.page-header {
  margin-bottom: var(--space-3xl);
  animation: fadeInUp 0.6s ease-out;
}

.header-main {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: var(--space-lg);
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

.header-badges {
  flex-shrink: 0;
  display: flex;
  gap: var(--space-sm);
  flex-wrap: wrap;
}

.badge-mono {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  padding: var(--space-sm) var(--space-lg);
  background: var(--color-ink);
  color: var(--color-amber);
  border-radius: 6px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.badge-verified {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-family: var(--font-mono);
  font-size: 0.85rem;
  padding: var(--space-sm) var(--space-lg);
  background: rgba(5, 150, 105, 0.1);
  color: #059669;
  border: 1px solid #059669;
  border-left-width: 3px;
  border-radius: 6px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.badge-pending {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  padding: var(--space-sm) var(--space-lg);
  background: rgba(217, 119, 6, 0.1);
  color: #d97706;
  border: 1px solid #d97706;
  border-left-width: 3px;
  border-radius: 6px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Stats Grid */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: var(--space-lg);
  margin-bottom: var(--space-3xl);
}

.stat-card {
  background: white;
  padding: var(--space-xl);
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  display: flex;
  gap: var(--space-lg);
  transition: all var(--transition-base);
  animation: fadeInUp 0.6s ease-out;
  animation-fill-mode: both;
}

.stat-card:nth-child(1) {
  animation-delay: 0.1s;
}
.stat-card:nth-child(2) {
  animation-delay: 0.2s;
}
.stat-card:nth-child(3) {
  animation-delay: 0.3s;
}
.stat-card:nth-child(4) {
  animation-delay: 0.4s;
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
  border-color: var(--color-electric);
}

.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-primary .stat-icon {
  background: rgba(0, 102, 255, 0.1);
  color: var(--color-electric);
}

.stat-secondary .stat-icon {
  background: rgba(255, 107, 53, 0.1);
  color: var(--color-amber);
}

.stat-warning .stat-icon {
  background: rgba(255, 204, 0, 0.1);
  color: var(--color-warning);
}

.stat-success .stat-icon {
  background: rgba(52, 199, 89, 0.1);
  color: var(--color-success);
}

.stat-content {
  flex: 1;
}

.stat-label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--color-gray-600);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: var(--space-xs);
}

.stat-value {
  font-family: var(--font-display);
  font-size: 2.5rem;
  color: var(--color-ink);
  line-height: 1;
  margin-bottom: var(--space-sm);
}

.stat-change {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 0.85rem;
  font-weight: 600;
}

.stat-change.positive {
  color: var(--color-success);
}

.stat-change.neutral {
  color: var(--color-gray-600);
}

/* Activity Section */
.activity-section {
  background: white;
  padding: var(--space-2xl);
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  margin-bottom: var(--space-3xl);
  animation: fadeInUp 0.6s ease-out 0.5s;
  animation-fill-mode: both;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-xl);
}

.section-header h2 {
  font-size: 1.5rem;
  color: var(--color-ink);
}

.btn-text {
  background: none;
  color: var(--color-electric);
  font-weight: 600;
  padding: var(--space-sm) var(--space-md);
  border-radius: 6px;
  transition: all var(--transition-fast);
}

.btn-text:hover {
  background: rgba(0, 102, 255, 0.1);
}

.activity-content {
  min-height: 200px;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-3xl) var(--space-xl);
  text-align: center;
}

.empty-state svg {
  color: var(--color-gray-300);
  margin-bottom: var(--space-xl);
}

.empty-state h3 {
  font-size: 1.25rem;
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

/* Activity List */
.activity-list {
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
}

.activity-item {
  display: flex;
  align-items: center;
  gap: var(--space-lg);
  padding: var(--space-lg);
  background: white;
  border: 2px solid var(--color-gray-200);
  border-radius: 12px;
  transition: all var(--transition-base);
}

.activity-item:hover {
  border-color: var(--color-electric);
  box-shadow: var(--shadow-sm);
}

.activity-logo {
  flex-shrink: 0;
}

.activity-logo .logo-placeholder {
  width: 48px;
  height: 48px;
  background: linear-gradient(
    135deg,
    var(--color-navy) 0%,
    var(--color-electric) 100%
  );
  border-radius: 8px;
  border-top: 3px solid var(--color-electric);
  border-right: 4px solid var(--color-amber);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  font-weight: 900;
  color: white;
  position: relative;
  overflow: hidden;
}

.activity-logo .logo-placeholder::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image: radial-gradient(
    circle,
    rgba(255, 255, 255, 0.1) 1px,
    transparent 1px
  );
  background-size: 8px 8px;
  opacity: 0.4;
}

.activity-logo .logo-placeholder span {
  position: relative;
  z-index: 1;
}

.activity-info {
  flex: 1;
  min-width: 0;
}

.activity-info h4 {
  font-size: 1rem;
  font-weight: 700;
  color: var(--color-ink);
  margin-bottom: var(--space-xs);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.activity-info p {
  font-size: 0.875rem;
  color: var(--color-gray-600);
  margin: 0;
}

.activity-meta {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: var(--space-sm);
  flex-shrink: 0;
}

.activity-time {
  font-size: 0.75rem;
  color: var(--color-gray-500);
  font-family: var(--font-mono);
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

.status-badge.status-reviewed,
.status-badge.status-reviewing {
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

/* Quick Actions */
.quick-actions {
  animation: fadeInUp 0.6s ease-out 0.6s;
  animation-fill-mode: both;
}

.quick-actions h2 {
  font-size: 1.5rem;
  color: var(--color-ink);
  margin-bottom: var(--space-xl);
}

.actions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: var(--space-lg);
}

.action-card {
  background: white;
  padding: var(--space-xl);
  border-radius: 16px;
  border: 2px solid var(--color-gray-200);
  display: flex;
  align-items: center;
  gap: var(--space-lg);
  transition: all var(--transition-base);
}

.action-card:hover {
  border-color: var(--color-electric);
  transform: translateX(4px);
  box-shadow: var(--shadow-md);
}

.action-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: var(--color-gray-100);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--color-electric);
  flex-shrink: 0;
  transition: all var(--transition-base);
}

.action-card:hover .action-icon {
  background: var(--color-electric);
  color: white;
}

.action-content {
  flex: 1;
}

.action-content h3 {
  font-size: 1.05rem;
  color: var(--color-ink);
  margin-bottom: 4px;
}

.action-content p {
  font-size: 0.9rem;
  color: var(--color-gray-600);
  margin: 0;
}

.action-arrow {
  color: var(--color-gray-300);
  flex-shrink: 0;
  transition: all var(--transition-base);
}

.action-card:hover .action-arrow {
  color: var(--color-electric);
  transform: translateX(4px);
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Responsive */
@media (max-width: 1024px) {
  .sidebar {
    width: 240px;
  }

  .main-content {
    margin-left: 240px;
  }
}

@media (max-width: 768px) {
  .sidebar {
    transform: translateX(-100%);
    transition: transform var(--transition-base);
  }

  .sidebar.open {
    transform: translateX(0);
  }

  .main-content {
    margin-left: 0;
  }

  .stats-grid {
    grid-template-columns: 1fr;
  }

  .actions-grid {
    grid-template-columns: 1fr;
  }

  .header-main {
    flex-direction: column;
  }

  .header-badges {
    align-self: flex-start;
  }
}
</style>
