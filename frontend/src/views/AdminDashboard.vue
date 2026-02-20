<script setup>
import { ref, onMounted, computed } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/stores/auth";
import api from "@/services/api";

const router = useRouter();
const authStore = useAuthStore();
const activeSection = ref("overview");
const loading = ref(true);
const stats = ref({
  total_students: 0,
  total_companies: 0,
  verified_companies: 0,
  pending_verification: 0,
  total_jobs: 0,
  active_jobs: 0,
  total_applications: 0,
  pending_applications: 0,
});

const users = ref([]);
const searchQuery = ref("");
const filterRole = ref("all");

const companies = ref([]);
const companySearchQuery = ref("");
const companyFilterStatus = ref("all");

const selectedUser = ref(null);
const selectedCompany = ref(null);
const selectedJob = ref(null);
const selectedApplication = ref(null);
const showUserDetail = ref(false);
const showCompanyDetail = ref(false);
const showJobDetail = ref(false);
const showApplicationDetail = ref(false);

const jobs = ref([]);
const jobSearchQuery = ref("");

const applications = ref([]);
const appFilterStatus = ref("all");

const isRefreshing = ref({
  users: false,
  companies: false,
  jobs: false,
  applications: false,
});

// Admin notes editing
const editingAdminNotes = ref(false);
const adminNotesText = ref("");
const savingAdminNotes = ref(false);

// Delete confirmations
const showDeleteUserModal = ref(false);
const showDeleteCompanyModal = ref(false);
const userToDelete = ref(null);
const companyToDelete = ref(null);
const deleting = ref(false);

// Computed
const filteredUsers = computed(() => {
  return users.value.filter((user) => {
    const matchesSearch =
      !searchQuery.value ||
      user.email.toLowerCase().includes(searchQuery.value.toLowerCase());
    const matchesRole =
      filterRole.value === "all" || user.role === filterRole.value;
    return matchesSearch && matchesRole;
  });
});

const filteredCompanies = computed(() => {
  return companies.value.filter((company) => {
    const matchesSearch =
      !companySearchQuery.value ||
      company.name
        ?.toLowerCase()
        .includes(companySearchQuery.value.toLowerCase()) ||
      company.contact_email
        ?.toLowerCase()
        .includes(companySearchQuery.value.toLowerCase());
    const matchesStatus =
      companyFilterStatus.value === "all" ||
      (companyFilterStatus.value === "verified" && company.is_verified) ||
      (companyFilterStatus.value === "pending" && !company.is_verified);
    return matchesSearch && matchesStatus;
  });
});

const filteredJobs = computed(() => {
  return jobs.value.filter((job) => {
    const matchesSearch =
      !jobSearchQuery.value ||
      job.title.toLowerCase().includes(jobSearchQuery.value.toLowerCase()) ||
      job.company_name
        ?.toLowerCase()
        .includes(jobSearchQuery.value.toLowerCase());
    return matchesSearch;
  });
});

const filteredApplications = computed(() => {
  return applications.value.filter((app) => {
    return (
      appFilterStatus.value === "all" || app.status === appFilterStatus.value
    );
  });
});

// Fetch data
const fetchStats = async () => {
  try {
    const response = await api.get("/api/admin/stats");
    stats.value = response.data;
  } catch (error) {
    console.error("Failed to fetch stats:", error);
  }
};

const fetchUsers = async (showAnimation = false) => {
  if (showAnimation) isRefreshing.value.users = true;
  try {
    const response = await api.get("/api/admin/users");
    users.value = response.data.users || [];
  } catch (error) {
    console.error("Failed to fetch users:", error);
  } finally {
    if (showAnimation) {
      setTimeout(() => {
        isRefreshing.value.users = false;
      }, 600);
    }
  }
};

const fetchCompanies = async (showAnimation = false) => {
  if (showAnimation) isRefreshing.value.companies = true;
  try {
    const response = await api.get("/api/admin/companies");
    companies.value = response.data.companies || [];
  } catch (error) {
    console.error("Failed to fetch companies:", error);
  } finally {
    if (showAnimation) {
      setTimeout(() => {
        isRefreshing.value.companies = false;
      }, 600);
    }
  }
};

const fetchJobs = async (showAnimation = false) => {
  if (showAnimation) isRefreshing.value.jobs = true;
  try {
    const response = await api.get("/api/admin/jobs");
    jobs.value = response.data.jobs || [];
  } catch (error) {
    console.error("Failed to fetch jobs:", error);
  } finally {
    if (showAnimation) {
      setTimeout(() => {
        isRefreshing.value.jobs = false;
      }, 600);
    }
  }
};

const fetchApplications = async (showAnimation = false) => {
  if (showAnimation) isRefreshing.value.applications = true;
  try {
    const response = await api.get("/api/admin/applications");
    applications.value = response.data.applications || [];
  } catch (error) {
    console.error("Failed to fetch applications:", error);
  } finally {
    if (showAnimation) {
      setTimeout(() => {
        isRefreshing.value.applications = false;
      }, 600);
    }
  }
};

const toggleUserStatus = async (userId) => {
  try {
    await api.put(`/api/admin/users/${userId}/toggle-active`);
    await fetchUsers();
    await fetchStats();
  } catch (error) {
    console.error("Failed to toggle user status:", error);
  }
};

const verifyCompany = async (companyId, isVerified) => {
  try {
    await api.put(`/api/admin/companies/${companyId}/verify`, {
      is_verified: isVerified,
    });
    await fetchCompanies();
    await fetchStats();
    if (selectedCompany.value && selectedCompany.value.id === companyId) {
      selectedCompany.value.is_verified = isVerified;
    }
  } catch (error) {
    console.error("Failed to verify company:", error);
  }
};

const viewUserDetails = async (userId) => {
  try {
    const response = await api.get(`/api/admin/users/${userId}`);
    selectedUser.value = response.data;
    showUserDetail.value = true;
  } catch (error) {
    console.error("Failed to fetch user details:", error);
  }
};

const viewCompanyDetails = (company) => {
  selectedCompany.value = company;
  showCompanyDetail.value = true;
};

const closeUserDetail = () => {
  showUserDetail.value = false;
  selectedUser.value = null;
};

const closeCompanyDetail = () => {
  showCompanyDetail.value = false;
  selectedCompany.value = null;
};

const viewJobDetails = (job) => {
  selectedJob.value = job;
  showJobDetail.value = true;
};

const closeJobDetail = () => {
  showJobDetail.value = false;
  selectedJob.value = null;
};

const viewApplicationDetails = (application) => {
  selectedApplication.value = application;
  showApplicationDetail.value = true;
  adminNotesText.value = application.admin_notes || "";
  editingAdminNotes.value = false;
};

const closeApplicationDetail = () => {
  showApplicationDetail.value = false;
  selectedApplication.value = null;
  editingAdminNotes.value = false;
  adminNotesText.value = "";
};

// Admin notes functions
const startEditingAdminNotes = () => {
  editingAdminNotes.value = true;
};

const cancelEditingAdminNotes = () => {
  adminNotesText.value = selectedApplication.value?.admin_notes || "";
  editingAdminNotes.value = false;
};

const saveAdminNotes = async () => {
  if (!selectedApplication.value) return;

  savingAdminNotes.value = true;
  try {
    const response = await api.put(
      `/api/admin/applications/${selectedApplication.value.id}/notes`,
      { admin_notes: adminNotesText.value },
    );

    // Update local data
    selectedApplication.value.admin_notes = adminNotesText.value;
    const appIndex = applications.value.findIndex(
      (a) => a.id === selectedApplication.value.id,
    );
    if (appIndex !== -1) {
      applications.value[appIndex].admin_notes = adminNotesText.value;
    }

    editingAdminNotes.value = false;
  } catch (error) {
    console.error("Failed to save admin notes:", error);
    alert("Failed to save admin notes. Please try again.");
  } finally {
    savingAdminNotes.value = false;
  }
};

// Delete user functions
const openDeleteUserModal = (user) => {
  userToDelete.value = user;
  showDeleteUserModal.value = true;
};

const closeDeleteUserModal = () => {
  showDeleteUserModal.value = false;
  userToDelete.value = null;
};

const confirmDeleteUser = async () => {
  if (!userToDelete.value) return;

  deleting.value = true;
  try {
    await api.delete(`/api/admin/users/${userToDelete.value.id}`);
    await fetchUsers();
    await fetchStats();
    closeDeleteUserModal();
    if (
      showUserDetail.value &&
      selectedUser.value?.id === userToDelete.value.id
    ) {
      closeUserDetail();
    }
  } catch (error) {
    console.error("Failed to delete user:", error);
    alert(
      error.response?.data?.message ||
        "Failed to delete user. Please try again.",
    );
  } finally {
    deleting.value = false;
  }
};

// Delete company functions
const openDeleteCompanyModal = (company) => {
  companyToDelete.value = company;
  showDeleteCompanyModal.value = true;
};

const closeDeleteCompanyModal = () => {
  showDeleteCompanyModal.value = false;
  companyToDelete.value = null;
};

const confirmDeleteCompany = async () => {
  if (!companyToDelete.value) return;

  deleting.value = true;
  try {
    await api.delete(`/api/admin/companies/${companyToDelete.value.id}`);
    await fetchCompanies();
    await fetchStats();
    closeDeleteCompanyModal();
    if (
      showCompanyDetail.value &&
      selectedCompany.value?.id === companyToDelete.value.id
    ) {
      closeCompanyDetail();
    }
  } catch (error) {
    console.error("Failed to delete company:", error);
    alert(
      error.response?.data?.message ||
        "Failed to delete company. Please try again.",
    );
  } finally {
    deleting.value = false;
  }
};

const setSection = (section) => {
  activeSection.value = section;
  if (section === "users" && users.value.length === 0) fetchUsers();
  if (section === "companies" && companies.value.length === 0) fetchCompanies();
  if (section === "jobs" && jobs.value.length === 0) fetchJobs();
  if (section === "applications" && applications.value.length === 0)
    fetchApplications();
};

const handleLogout = async () => {
  await authStore.logout();
  router.push("/login");
};

onMounted(async () => {
  loading.value = true;
  await fetchStats();
  loading.value = false;
});

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleDateString("en-US", {
    year: "numeric",
    month: "short",
    day: "numeric",
  });
};

const formatSalary = (min, max, currency) => {
  if (!min && !max) return "Not specified";
  const curr = currency || "INR";
  if (min && max) return `${curr} ${min} - ${max}`;
  if (min) return `${curr} ${min}+`;
  return `${curr} ${max}`;
};
</script>

<template>
  <div v-if="!authStore.initialized" class="loading-screen">
    <div class="loading-spinner"></div>
    <p>Loading...</p>
  </div>
  <div v-else class="admin-dashboard">
    <!-- Header -->
    <header class="dash-header">
      <div class="header-content">
        <div class="header-title">
          <h1><span class="accent">//</span> ADMIN CONTROL</h1>
          <p class="system-status">
            <span class="status-dot"></span>
            System Operational
          </p>
        </div>
        <div class="header-actions">
          <button
            v-for="section in [
              'overview',
              'users',
              'companies',
              'jobs',
              'applications',
            ]"
            :key="section"
            @click="setSection(section)"
            :class="['tab-btn', { active: activeSection === section }]"
          >
            {{ section.toUpperCase() }}
          </button>
        </div>
        <div class="header-user">
          <div class="user-info">
            <span class="user-email">{{
              authStore.user?.email || "Admin"
            }}</span>
            <span class="user-role">ADMIN ACCESS</span>
          </div>
          <button @click="handleLogout" class="logout-btn">
            <svg
              width="18"
              height="18"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
            >
              <path
                d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4M16 17l5-5-5-5M21 12H9"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              />
            </svg>
            LOGOUT
          </button>
        </div>
      </div>
    </header>

    <!-- Overview Section -->
    <div v-if="activeSection === 'overview'" class="overview-section">
      <div class="stats-grid" v-if="!loading">
        <div class="stat-card" style="animation-delay: 0s">
          <div class="stat-label">STUDENTS</div>
          <div class="stat-value">{{ stats.total_students }}</div>
          <div class="stat-bar"></div>
        </div>
        <div class="stat-card" style="animation-delay: 0.1s">
          <div class="stat-label">COMPANIES</div>
          <div class="stat-value">{{ stats.total_companies }}</div>
          <div class="stat-sublabel">
            {{ stats.verified_companies }} Verified
          </div>
          <div class="stat-bar"></div>
        </div>
        <div class="stat-card featured" style="animation-delay: 0.2s">
          <div class="stat-label">TOTAL JOBS</div>
          <div class="stat-value">{{ stats.total_jobs }}</div>
          <div class="stat-sublabel">{{ stats.active_jobs }} Active</div>
          <div class="stat-bar accent-bar"></div>
        </div>
        <div class="stat-card featured" style="animation-delay: 0.3s">
          <div class="stat-label">APPLICATIONS</div>
          <div class="stat-value">{{ stats.total_applications }}</div>
          <div class="stat-sublabel">
            {{ stats.pending_applications }} Pending
          </div>
          <div class="stat-bar accent-bar"></div>
        </div>
      </div>

      <div class="quick-actions">
        <h2><span class="accent">//</span> Quick Actions</h2>
        <div class="action-grid">
          <button @click="setSection('users')" class="action-card">
            <div class="action-icon">
              <svg
                width="48"
                height="48"
                viewBox="0 0 24 24"
                fill="none"
                class="icon-svg"
              >
                <circle
                  cx="12"
                  cy="8"
                  r="3"
                  stroke="currentColor"
                  stroke-width="1.5"
                  class="icon-part-1"
                />
                <path
                  d="M4 21c0-3.5 3.5-6 8-6s8 2.5 8 6"
                  stroke="currentColor"
                  stroke-width="1.5"
                  stroke-linecap="round"
                  class="icon-part-2"
                />
                <circle
                  cx="18"
                  cy="6"
                  r="2"
                  stroke="currentColor"
                  stroke-width="1.5"
                  class="icon-part-3"
                />
                <path
                  d="M19 13c2.5 0 4 1.5 4 3.5"
                  stroke="currentColor"
                  stroke-width="1.5"
                  stroke-linecap="round"
                  class="icon-part-3"
                />
              </svg>
            </div>
            <div class="action-title">Manage Users</div>
            <div class="action-desc">View, activate or deactivate users</div>
          </button>
          <button @click="setSection('companies')" class="action-card">
            <div class="action-icon">
              <svg
                width="48"
                height="48"
                viewBox="0 0 24 24"
                fill="none"
                class="icon-svg"
              >
                <rect
                  x="3"
                  y="5"
                  width="18"
                  height="16"
                  rx="1"
                  stroke="currentColor"
                  stroke-width="1.5"
                  class="icon-part-1"
                />
                <rect
                  x="7"
                  y="9"
                  width="3"
                  height="3"
                  fill="currentColor"
                  class="icon-part-2"
                  opacity="0.7"
                />
                <rect
                  x="14"
                  y="9"
                  width="3"
                  height="3"
                  fill="currentColor"
                  class="icon-part-3"
                  opacity="0.7"
                />
                <rect
                  x="7"
                  y="14"
                  width="3"
                  height="3"
                  fill="currentColor"
                  class="icon-part-4"
                  opacity="0.7"
                />
                <rect
                  x="14"
                  y="14"
                  width="3"
                  height="3"
                  fill="currentColor"
                  class="icon-part-5"
                  opacity="0.7"
                />
                <path
                  d="M3 8h18"
                  stroke="currentColor"
                  stroke-width="1.5"
                  class="icon-part-1"
                />
              </svg>
            </div>
            <div class="action-title">Verify Companies</div>
            <div class="action-desc">Review and verify company profiles</div>
          </button>
          <button @click="setSection('jobs')" class="action-card">
            <div class="action-icon">
              <svg
                width="48"
                height="48"
                viewBox="0 0 24 24"
                fill="none"
                class="icon-svg"
              >
                <rect
                  x="4"
                  y="7"
                  width="16"
                  height="13"
                  rx="1"
                  stroke="currentColor"
                  stroke-width="1.5"
                  class="icon-part-1"
                />
                <path
                  d="M8 7V5a1 1 0 011-1h6a1 1 0 011 1v2"
                  stroke="currentColor"
                  stroke-width="1.5"
                  class="icon-part-2"
                />
                <path
                  d="M12 11v6"
                  stroke="currentColor"
                  stroke-width="1.5"
                  stroke-linecap="round"
                  class="icon-part-3"
                />
                <circle
                  cx="12"
                  cy="14"
                  r="1.5"
                  fill="currentColor"
                  class="icon-part-4"
                />
              </svg>
            </div>
            <div class="action-title">Manage Jobs</div>
            <div class="action-desc">Monitor all job postings</div>
          </button>
          <button @click="setSection('applications')" class="action-card">
            <div class="action-icon">
              <svg
                width="48"
                height="48"
                viewBox="0 0 24 24"
                fill="none"
                class="icon-svg"
              >
                <rect
                  x="5"
                  y="3"
                  width="14"
                  height="18"
                  rx="1"
                  stroke="currentColor"
                  stroke-width="1.5"
                  class="icon-part-1"
                />
                <path
                  d="M9 8h6"
                  stroke="currentColor"
                  stroke-width="1.5"
                  stroke-linecap="round"
                  class="icon-part-2"
                />
                <path
                  d="M9 12h6"
                  stroke="currentColor"
                  stroke-width="1.5"
                  stroke-linecap="round"
                  class="icon-part-3"
                />
                <path
                  d="M9 16h4"
                  stroke="currentColor"
                  stroke-width="1.5"
                  stroke-linecap="round"
                  class="icon-part-4"
                />
              </svg>
            </div>
            <div class="action-title">Applications</div>
            <div class="action-desc">Track application status</div>
          </button>
        </div>
      </div>
    </div>

    <!-- Users Section -->
    <div v-if="activeSection === 'users'" class="content-section">
      <div class="section-header">
        <h2><span class="accent">//</span> User Management</h2>
        <div class="filters">
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search by email..."
            class="search-input"
          />
          <select v-model="filterRole" class="filter-select">
            <option value="all">All Roles</option>
            <option value="student">Students</option>
            <option value="company">Companies</option>
            <option value="admin">Admins</option>
          </select>
          <button
            @click="fetchUsers(true)"
            class="refresh-btn"
            :class="{ refreshing: isRefreshing.users }"
          >
            <svg viewBox="0 0 24 24" class="refresh-icon">
              <path
                d="M17.65 6.35C16.2 4.9 14.21 4 12 4c-4.42 0-7.99 3.58-7.99 8s3.57 8 7.99 8c3.73 0 6.84-2.55 7.73-6h-2.08c-.82 2.33-3.04 4-5.65 4-3.31 0-6-2.69-6-6s2.69-6 6-6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"
              />
            </svg>
            Refresh
          </button>
        </div>
      </div>

      <div class="data-table">
        <div class="table-header">
          <span class="col-id">ID</span>
          <span class="col-email">EMAIL</span>
          <span class="col-role">ROLE</span>
          <span class="col-status">STATUS</span>
          <span class="col-actions">ACTIONS</span>
        </div>
        <div
          v-for="user in filteredUsers"
          :key="user.id"
          class="table-row clickable"
          @click="viewUserDetails(user.id)"
        >
          <span class="col-id">{{ user.id }}</span>
          <span class="col-email">{{ user.email }}</span>
          <span class="col-role">
            <span :class="['role-badge', user.role]">{{ user.role }}</span>
          </span>
          <span class="col-status">
            <span
              :class="['status-badge', user.is_active ? 'active' : 'inactive']"
            >
              {{ user.is_active ? "Active" : "Inactive" }}
            </span>
          </span>
          <span class="col-actions">
            <button
              @click.stop="toggleUserStatus(user.id)"
              :class="[
                'action-btn',
                user.is_active ? 'deactivate' : 'activate',
              ]"
            >
              {{ user.is_active ? "Deactivate" : "Activate" }}
            </button>
            <button
              @click.stop="openDeleteUserModal(user)"
              class="action-btn delete"
            >
              Delete
            </button>
          </span>
        </div>
        <div v-if="filteredUsers.length === 0" class="empty-state">
          <p>No users found</p>
        </div>
      </div>
    </div>

    <!-- Companies Section -->
    <div v-if="activeSection === 'companies'" class="content-section">
      <div class="section-header">
        <h2><span class="accent">//</span> Company Verification</h2>
        <div class="filters">
          <input
            v-model="companySearchQuery"
            type="text"
            placeholder="Search companies..."
            class="search-input"
          />
          <select v-model="companyFilterStatus" class="filter-select">
            <option value="all">All Status</option>
            <option value="verified">Verified</option>
            <option value="pending">Pending Verification</option>
          </select>
          <button
            @click="fetchCompanies(true)"
            class="refresh-btn"
            :class="{ refreshing: isRefreshing.companies }"
          >
            <svg viewBox="0 0 24 24" class="refresh-icon">
              <path
                d="M17.65 6.35C16.2 4.9 14.21 4 12 4c-4.42 0-7.99 3.58-7.99 8s3.57 8 7.99 8c3.73 0 6.84-2.55 7.73-6h-2.08c-.82 2.33-3.04 4-5.65 4-3.31 0-6-2.69-6-6s2.69-6 6-6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"
              />
            </svg>
            Refresh
          </button>
        </div>
      </div>

      <div class="companies-grid">
        <div
          v-for="company in filteredCompanies"
          :key="company.id"
          class="company-card clickable"
          @click="viewCompanyDetails(company)"
        >
          <div class="company-header">
            <div class="company-logo-box">
              {{ company.name?.charAt(0).toUpperCase() || "C" }}
            </div>
            <div class="company-info">
              <h3 class="company-name">
                {{ company.name || "Unnamed Company" }}
              </h3>
              <p class="company-email">{{ company.contact_email }}</p>
            </div>
            <div class="verification-badge">
              <span v-if="company.is_verified" class="verified">
                <svg
                  width="16"
                  height="16"
                  fill="currentColor"
                  viewBox="0 0 20 20"
                >
                  <path
                    fill-rule="evenodd"
                    d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                    clip-rule="evenodd"
                  />
                </svg>
                VERIFIED
              </span>
              <span v-else class="pending">
                <svg
                  width="16"
                  height="16"
                  fill="currentColor"
                  viewBox="0 0 20 20"
                >
                  <path
                    fill-rule="evenodd"
                    d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z"
                    clip-rule="evenodd"
                  />
                </svg>
                PENDING
              </span>
            </div>
          </div>

          <div class="company-preview">
            <div class="detail-row" v-if="company.industry">
              <span class="detail-label">Industry:</span>
              <span class="detail-value">{{ company.industry }}</span>
            </div>
            <div class="detail-row" v-if="company.city">
              <span class="detail-label">Location:</span>
              <span class="detail-value"
                >{{ company.city
                }}{{ company.state ? ", " + company.state : "" }}</span
              >
            </div>
            <div class="detail-row">
              <span class="detail-label">Registered:</span>
              <span class="detail-value">{{
                formatDate(company.created_at)
              }}</span>
            </div>
          </div>

          <div class="company-actions">
            <button
              @click.stop="openDeleteCompanyModal(company)"
              class="action-btn delete compact"
            >
              Delete Company
            </button>
          </div>

          <div class="company-click-hint">
            Click to view full details and verify →
          </div>
        </div>
        <div v-if="filteredCompanies.length === 0" class="empty-state">
          <p>No companies found</p>
        </div>
      </div>
    </div>

    <!-- Jobs Section -->
    <div v-if="activeSection === 'jobs'" class="content-section">
      <div class="section-header">
        <h2><span class="accent">//</span> Job Management</h2>
        <div class="filters">
          <input
            v-model="jobSearchQuery"
            type="text"
            placeholder="Search jobs or companies..."
            class="search-input"
          />
          <button
            @click="fetchJobs(true)"
            class="refresh-btn"
            :class="{ refreshing: isRefreshing.jobs }"
          >
            <svg viewBox="0 0 24 24" class="refresh-icon">
              <path
                d="M17.65 6.35C16.2 4.9 14.21 4 12 4c-4.42 0-7.99 3.58-7.99 8s3.57 8 7.99 8c3.73 0 6.84-2.55 7.73-6h-2.08c-.82 2.33-3.04 4-5.65 4-3.31 0-6-2.69-6-6s2.69-6 6-6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"
              />
            </svg>
            Refresh
          </button>
        </div>
      </div>

      <div class="jobs-grid">
        <div
          v-for="job in filteredJobs"
          :key="job.id"
          class="job-card clickable"
          @click="viewJobDetails(job)"
        >
          <div class="job-header">
            <h3>{{ job.title }}</h3>
            <span
              :class="['job-status', job.is_active ? 'active' : 'inactive']"
            >
              {{ job.is_active ? "● ACTIVE" : "○ INACTIVE" }}
            </span>
          </div>
          <div class="job-company">
            {{ job.company?.name || "Unknown Company" }}
          </div>
          <div class="job-details">
            <span class="job-detail">📍 {{ job.location || "N/A" }}</span>
            <span class="job-detail"
              >💰
              {{
                formatSalary(job.salary_min, job.salary_max, job.currency)
              }}</span
            >
            <span class="job-detail">📅 {{ formatDate(job.posted_date) }}</span>
          </div>
          <div class="job-footer">
            <span class="job-type">{{ job.job_type || "N/A" }}</span>
            <span class="job-apps"
              >{{ job.application_count || 0 }} applications</span
            >
          </div>
        </div>
        <div v-if="filteredJobs.length === 0" class="empty-state">
          <p>No jobs found</p>
        </div>
      </div>
    </div>

    <!-- Applications Section -->
    <div v-if="activeSection === 'applications'" class="content-section">
      <div class="section-header">
        <h2><span class="accent">//</span> Applications Overview</h2>
        <div class="filters">
          <select v-model="appFilterStatus" class="filter-select">
            <option value="all">All Status</option>
            <option value="pending">Pending</option>
            <option value="reviewed">Reviewed</option>
            <option value="shortlisted">Shortlisted</option>
            <option value="rejected">Rejected</option>
            <option value="accepted">Accepted</option>
          </select>
          <button
            @click="fetchApplications(true)"
            class="refresh-btn"
            :class="{ refreshing: isRefreshing.applications }"
          >
            <svg viewBox="0 0 24 24" class="refresh-icon">
              <path
                d="M17.65 6.35C16.2 4.9 14.21 4 12 4c-4.42 0-7.99 3.58-7.99 8s3.57 8 7.99 8c3.73 0 6.84-2.55 7.73-6h-2.08c-.82 2.33-3.04 4-5.65 4-3.31 0-6-2.69-6-6s2.69-6 6-6c1.66 0 3.14.69 4.22 1.78L13 11h7V4l-2.35 2.35z"
              />
            </svg>
            Refresh
          </button>
        </div>
      </div>

      <div class="data-table">
        <div class="table-header">
          <span class="col-id">ID</span>
          <span class="col-student">STUDENT</span>
          <span class="col-job">JOB</span>
          <span class="col-date">APPLIED</span>
          <span class="col-status">STATUS</span>
        </div>
        <div
          v-for="app in filteredApplications"
          :key="app.id"
          class="table-row clickable"
          @click="viewApplicationDetails(app)"
        >
          <span class="col-id">{{ app.id }}</span>
          <span class="col-student">{{
            app.student
              ? `${app.student.first_name} ${app.student.last_name}`
              : "N/A"
          }}</span>
          <span class="col-job">{{ app.job?.title || "N/A" }}</span>
          <span class="col-date">{{ formatDate(app.applied_date) }}</span>
          <span class="col-status">
            <span :class="['status-badge', app.status]">{{ app.status }}</span>
          </span>
        </div>
        <div v-if="filteredApplications.length === 0" class="empty-state">
          <p>No applications found</p>
        </div>
      </div>
    </div>

    <!-- User Detail Modal -->
    <div
      v-if="showUserDetail && selectedUser"
      class="modal-overlay"
      @click="closeUserDetail"
    >
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2><span class="accent">//</span> User Details</h2>
          <button @click="closeUserDetail" class="close-btn">×</button>
        </div>
        <div class="modal-body">
          <div class="detail-grid">
            <div class="detail-item">
              <span class="detail-label">ID:</span>
              <span class="detail-value">{{ selectedUser.id }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Email:</span>
              <span class="detail-value">{{ selectedUser.email }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Role:</span>
              <span :class="['role-badge', selectedUser.role]">{{
                selectedUser.role
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Status:</span>
              <span
                :class="[
                  'status-badge',
                  selectedUser.is_active ? 'active' : 'inactive',
                ]"
              >
                {{ selectedUser.is_active ? "Active" : "Inactive" }}
              </span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Created:</span>
              <span class="detail-value">{{
                formatDate(selectedUser.created_at)
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Last Updated:</span>
              <span class="detail-value">{{
                formatDate(selectedUser.updated_at)
              }}</span>
            </div>
          </div>

          <!-- Student Profile if exists -->
          <div
            v-if="selectedUser.role === 'student' && selectedUser.profile"
            class="profile-section"
          >
            <h3><span class="accent">//</span> Student Profile</h3>
            <div class="detail-grid">
              <div class="detail-item">
                <span class="detail-label">Name:</span>
                <span class="detail-value"
                  >{{ selectedUser.profile.first_name }}
                  {{ selectedUser.profile.last_name }}</span
                >
              </div>
              <div class="detail-item">
                <span class="detail-label">Enrollment:</span>
                <span class="detail-value">{{
                  selectedUser.profile.enrollment_number || "N/A"
                }}</span>
              </div>
              <div class="detail-item">
                <span class="detail-label">Department:</span>
                <span class="detail-value">{{
                  selectedUser.profile.department || "N/A"
                }}</span>
              </div>
              <div class="detail-item">
                <span class="detail-label">Course:</span>
                <span class="detail-value">{{
                  selectedUser.profile.course || "N/A"
                }}</span>
              </div>
              <div class="detail-item">
                <span class="detail-label">Batch Year:</span>
                <span class="detail-value">{{
                  selectedUser.profile.batch_year || "N/A"
                }}</span>
              </div>
              <div class="detail-item">
                <span class="detail-label">CGPA:</span>
                <span class="detail-value">{{
                  selectedUser.profile.cgpa || "N/A"
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedUser.profile.phone">
                <span class="detail-label">Phone:</span>
                <span class="detail-value">{{
                  selectedUser.profile.phone
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedUser.profile.linkedin_url">
                <span class="detail-label">LinkedIn:</span>
                <a
                  :href="selectedUser.profile.linkedin_url"
                  target="_blank"
                  class="detail-link"
                  >View Profile</a
                >
              </div>
            </div>
          </div>

          <!-- Company Profile if exists -->
          <div
            v-if="selectedUser.role === 'company' && selectedUser.profile"
            class="profile-section"
          >
            <h3><span class="accent">//</span> Company Profile</h3>
            <div class="detail-grid">
              <div class="detail-item">
                <span class="detail-label">Name:</span>
                <span class="detail-value">{{
                  selectedUser.profile.name || "N/A"
                }}</span>
              </div>
              <div class="detail-item">
                <span class="detail-label">Industry:</span>
                <span class="detail-value">{{
                  selectedUser.profile.industry || "N/A"
                }}</span>
              </div>
              <div class="detail-item">
                <span class="detail-label">Contact Person:</span>
                <span class="detail-value">{{
                  selectedUser.profile.contact_person || "N/A"
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedUser.profile.website">
                <span class="detail-label">Website:</span>
                <a
                  :href="selectedUser.profile.website"
                  target="_blank"
                  class="detail-link"
                  >{{ selectedUser.profile.website }}</a
                >
              </div>
            </div>
          </div>
        </div>
        <div class="modal-footer">
          <button
            @click="
              toggleUserStatus(selectedUser.id);
              closeUserDetail();
            "
            :class="[
              'action-btn',
              selectedUser.is_active ? 'deactivate' : 'activate',
            ]"
          >
            {{ selectedUser.is_active ? "Deactivate User" : "Activate User" }}
          </button>
        </div>
      </div>
    </div>

    <!-- Company Detail Modal -->
    <div
      v-if="showCompanyDetail && selectedCompany"
      class="modal-overlay"
      @click="closeCompanyDetail"
    >
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2><span class="accent">//</span> Company Details</h2>
          <button @click="closeCompanyDetail" class="close-btn">×</button>
        </div>
        <div class="modal-body">
          <div class="company-detail-header">
            <div class="company-logo-box-large">
              {{ selectedCompany.name?.charAt(0).toUpperCase() || "C" }}
            </div>
            <div>
              <h3>{{ selectedCompany.name || "Unnamed Company" }}</h3>
              <div class="verification-badge">
                <span v-if="selectedCompany.is_verified" class="verified">
                  <svg
                    width="16"
                    height="16"
                    fill="currentColor"
                    viewBox="0 0 20 20"
                  >
                    <path
                      fill-rule="evenodd"
                      d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                      clip-rule="evenodd"
                    />
                  </svg>
                  VERIFIED
                </span>
                <span v-else class="pending">
                  <svg
                    width="16"
                    height="16"
                    fill="currentColor"
                    viewBox="0 0 20 20"
                  >
                    <path
                      fill-rule="evenodd"
                      d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z"
                      clip-rule="evenodd"
                    />
                  </svg>
                  PENDING VERIFICATION
                </span>
              </div>
            </div>
          </div>

          <div class="detail-grid">
            <div class="detail-item">
              <span class="detail-label">Contact Email:</span>
              <span class="detail-value">{{
                selectedCompany.contact_email
              }}</span>
            </div>
            <div class="detail-item" v-if="selectedCompany.contact_person">
              <span class="detail-label">Contact Person:</span>
              <span class="detail-value">{{
                selectedCompany.contact_person
              }}</span>
            </div>
            <div class="detail-item" v-if="selectedCompany.contact_phone">
              <span class="detail-label">Phone:</span>
              <span class="detail-value">{{
                selectedCompany.contact_phone
              }}</span>
            </div>
            <div class="detail-item" v-if="selectedCompany.industry">
              <span class="detail-label">Industry:</span>
              <span class="detail-value">{{ selectedCompany.industry }}</span>
            </div>
            <div class="detail-item" v-if="selectedCompany.website">
              <span class="detail-label">Website:</span>
              <a
                :href="selectedCompany.website"
                target="_blank"
                class="detail-link"
                >{{ selectedCompany.website }}</a
              >
            </div>
            <div class="detail-item" v-if="selectedCompany.city">
              <span class="detail-label">Location:</span>
              <span class="detail-value"
                >{{ selectedCompany.city
                }}{{ selectedCompany.state ? ", " + selectedCompany.state : ""
                }}{{
                  selectedCompany.country ? ", " + selectedCompany.country : ""
                }}</span
              >
            </div>
            <div class="detail-item" v-if="selectedCompany.address">
              <span class="detail-label">Address:</span>
              <span class="detail-value">{{ selectedCompany.address }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Registered:</span>
              <span class="detail-value">{{
                formatDate(selectedCompany.created_at)
              }}</span>
            </div>
          </div>

          <div v-if="selectedCompany.description" class="description-section">
            <h4>About Company</h4>
            <p>{{ selectedCompany.description }}</p>
          </div>
        </div>
        <div class="modal-footer">
          <button
            v-if="!selectedCompany.is_verified"
            @click="
              verifyCompany(selectedCompany.id, true);
              closeCompanyDetail();
            "
            class="verify-btn"
          >
            <svg width="16" height="16" fill="currentColor" viewBox="0 0 20 20">
              <path
                fill-rule="evenodd"
                d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z"
                clip-rule="evenodd"
              />
            </svg>
            Verify Company
          </button>
          <button
            v-else
            @click="
              verifyCompany(selectedCompany.id, false);
              closeCompanyDetail();
            "
            class="unverify-btn"
          >
            <svg width="16" height="16" fill="currentColor" viewBox="0 0 20 20">
              <path
                fill-rule="evenodd"
                d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z"
                clip-rule="evenodd"
              />
            </svg>
            Revoke Verification
          </button>
        </div>
      </div>
    </div>

    <!-- Job Detail Modal -->
    <div
      v-if="showJobDetail && selectedJob"
      class="modal-overlay"
      @click="closeJobDetail"
    >
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2><span class="accent">//</span> Job Details</h2>
          <button @click="closeJobDetail" class="close-btn">×</button>
        </div>
        <div class="modal-body">
          <div class="detail-grid">
            <div class="detail-item">
              <span class="detail-label">Job Title:</span>
              <span class="detail-value">{{ selectedJob.title }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Company:</span>
              <span class="detail-value">{{
                selectedJob.company?.name || "Unknown"
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Job Type:</span>
              <span class="detail-value">{{
                selectedJob.job_type || "N/A"
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Work Mode:</span>
              <span class="detail-value">{{
                selectedJob.work_mode || "N/A"
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Location:</span>
              <span class="detail-value">{{
                selectedJob.location || "N/A"
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Salary:</span>
              <span class="detail-value">{{
                formatSalary(
                  selectedJob.salary_min,
                  selectedJob.salary_max,
                  selectedJob.currency,
                )
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Positions:</span>
              <span class="detail-value">{{
                selectedJob.total_positions || "N/A"
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Min CGPA:</span>
              <span class="detail-value">{{
                selectedJob.min_cgpa || "N/A"
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Posted Date:</span>
              <span class="detail-value">{{
                formatDate(selectedJob.posted_date)
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Deadline:</span>
              <span class="detail-value">{{
                selectedJob.application_deadline
                  ? formatDate(selectedJob.application_deadline)
                  : "N/A"
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Status:</span>
              <span
                :class="[
                  'job-status',
                  selectedJob.is_active ? 'active' : 'inactive',
                ]"
              >
                {{ selectedJob.is_active ? "ACTIVE" : "INACTIVE" }}
              </span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Applications:</span>
              <span class="detail-value">{{
                selectedJob.application_count || 0
              }}</span>
            </div>
          </div>

          <div v-if="selectedJob.description" class="description-section">
            <h4>Job Description</h4>
            <p>{{ selectedJob.description }}</p>
          </div>

          <div v-if="selectedJob.requirements" class="description-section">
            <h4>Requirements</h4>
            <p>{{ selectedJob.requirements }}</p>
          </div>

          <div v-if="selectedJob.responsibilities" class="description-section">
            <h4>Responsibilities</h4>
            <p>{{ selectedJob.responsibilities }}</p>
          </div>

          <div v-if="selectedJob.eligible_courses" class="description-section">
            <h4>Eligible Courses</h4>
            <p>{{ selectedJob.eligible_courses }}</p>
          </div>

          <div
            v-if="selectedJob.eligible_departments"
            class="description-section"
          >
            <h4>Eligible Departments</h4>
            <p>{{ selectedJob.eligible_departments }}</p>
          </div>

          <div
            v-if="selectedJob.eligible_batch_years"
            class="description-section"
          >
            <h4>Eligible Batch Years</h4>
            <p>{{ selectedJob.eligible_batch_years }}</p>
          </div>

          <div v-if="selectedJob.company" class="description-section">
            <h4>Company Information</h4>
            <div class="detail-grid">
              <div class="detail-item" v-if="selectedJob.company.industry">
                <span class="detail-label">Industry:</span>
                <span class="detail-value">{{
                  selectedJob.company.industry
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedJob.company.website">
                <span class="detail-label">Website:</span>
                <a
                  :href="selectedJob.company.website"
                  target="_blank"
                  class="detail-link"
                  >{{ selectedJob.company.website }}</a
                >
              </div>
              <div class="detail-item" v-if="selectedJob.company.contact_email">
                <span class="detail-label">Contact:</span>
                <span class="detail-value">{{
                  selectedJob.company.contact_email
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedJob.company.city">
                <span class="detail-label">Location:</span>
                <span class="detail-value"
                  >{{ selectedJob.company.city
                  }}{{
                    selectedJob.company.state
                      ? ", " + selectedJob.company.state
                      : ""
                  }}</span
                >
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Application Detail Modal -->
    <div
      v-if="showApplicationDetail && selectedApplication"
      class="modal-overlay"
      @click="closeApplicationDetail"
    >
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h2><span class="accent">//</span> Application Details</h2>
          <button @click="closeApplicationDetail" class="close-btn">×</button>
        </div>
        <div class="modal-body">
          <div class="detail-grid">
            <div class="detail-item">
              <span class="detail-label">Application ID:</span>
              <span class="detail-value">{{ selectedApplication.id }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Status:</span>
              <span :class="['status-badge', selectedApplication.status]">{{
                selectedApplication.status
              }}</span>
            </div>
            <div class="detail-item">
              <span class="detail-label">Applied Date:</span>
              <span class="detail-value">{{
                formatDate(selectedApplication.applied_date)
              }}</span>
            </div>
            <div class="detail-item" v-if="selectedApplication.reviewed_date">
              <span class="detail-label">Reviewed Date:</span>
              <span class="detail-value">{{
                formatDate(selectedApplication.reviewed_date)
              }}</span>
            </div>
          </div>

          <!-- Student Information -->
          <div v-if="selectedApplication.student" class="description-section">
            <h4>Student Information</h4>
            <div class="detail-grid">
              <div class="detail-item">
                <span class="detail-label">Name:</span>
                <span class="detail-value"
                  >{{ selectedApplication.student.first_name }}
                  {{ selectedApplication.student.last_name }}</span
                >
              </div>
              <div class="detail-item" v-if="selectedApplication.student.phone">
                <span class="detail-label">Phone:</span>
                <span class="detail-value">{{
                  selectedApplication.student.phone
                }}</span>
              </div>
              <div
                class="detail-item"
                v-if="selectedApplication.student.enrollment_number"
              >
                <span class="detail-label">Enrollment:</span>
                <span class="detail-value">{{
                  selectedApplication.student.enrollment_number
                }}</span>
              </div>
              <div
                class="detail-item"
                v-if="selectedApplication.student.department"
              >
                <span class="detail-label">Department:</span>
                <span class="detail-value">{{
                  selectedApplication.student.department
                }}</span>
              </div>
              <div
                class="detail-item"
                v-if="selectedApplication.student.course"
              >
                <span class="detail-label">Course:</span>
                <span class="detail-value">{{
                  selectedApplication.student.course
                }}</span>
              </div>
              <div
                class="detail-item"
                v-if="selectedApplication.student.batch_year"
              >
                <span class="detail-label">Batch Year:</span>
                <span class="detail-value">{{
                  selectedApplication.student.batch_year
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedApplication.student.cgpa">
                <span class="detail-label">CGPA:</span>
                <span class="detail-value">{{
                  selectedApplication.student.cgpa
                }}</span>
              </div>
              <div
                class="detail-item"
                v-if="selectedApplication.student.linkedin_url"
              >
                <span class="detail-label">LinkedIn:</span>
                <a
                  :href="selectedApplication.student.linkedin_url"
                  target="_blank"
                  class="detail-link"
                  >View Profile</a
                >
              </div>
              <div
                class="detail-item"
                v-if="selectedApplication.student.github_url"
              >
                <span class="detail-label">GitHub:</span>
                <a
                  :href="selectedApplication.student.github_url"
                  target="_blank"
                  class="detail-link"
                  >View Profile</a
                >
              </div>
              <div
                class="detail-item"
                v-if="selectedApplication.student.resume_url"
              >
                <span class="detail-label">Resume:</span>
                <a
                  :href="selectedApplication.student.resume_url"
                  target="_blank"
                  class="detail-link"
                  >Download Resume</a
                >
              </div>
            </div>
          </div>

          <!-- Job Information -->
          <div v-if="selectedApplication.job" class="description-section">
            <h4>Job Information</h4>
            <div class="detail-grid">
              <div class="detail-item">
                <span class="detail-label">Job Title:</span>
                <span class="detail-value">{{
                  selectedApplication.job.title
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedApplication.job.company">
                <span class="detail-label">Company:</span>
                <span class="detail-value">{{
                  selectedApplication.job.company.name
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedApplication.job.job_type">
                <span class="detail-label">Job Type:</span>
                <span class="detail-value">{{
                  selectedApplication.job.job_type
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedApplication.job.location">
                <span class="detail-label">Location:</span>
                <span class="detail-value">{{
                  selectedApplication.job.location
                }}</span>
              </div>
              <div class="detail-item" v-if="selectedApplication.job.work_mode">
                <span class="detail-label">Work Mode:</span>
                <span class="detail-value">{{
                  selectedApplication.job.work_mode
                }}</span>
              </div>
            </div>
          </div>

          <!-- Cover Letter -->
          <div
            v-if="selectedApplication.cover_letter"
            class="description-section"
          >
            <h4>Cover Letter</h4>
            <p>{{ selectedApplication.cover_letter }}</p>
          </div>

          <!-- Company Notes -->
          <div
            v-if="selectedApplication.company_notes"
            class="description-section"
          >
            <h4>Company Notes</h4>
            <p>{{ selectedApplication.company_notes }}</p>
          </div>

          <!-- Admin Notes Section -->
          <div class="description-section admin-notes-section">
            <div class="admin-notes-header">
              <h4>Admin Notes</h4>
              <button
                v-if="!editingAdminNotes"
                @click="startEditingAdminNotes"
                class="edit-notes-btn"
              >
                {{ selectedApplication.admin_notes ? "Edit" : "Add Notes" }}
              </button>
            </div>

            <div
              v-if="!editingAdminNotes && selectedApplication.admin_notes"
              class="notes-display"
            >
              <p>{{ selectedApplication.admin_notes }}</p>
            </div>

            <div
              v-if="!editingAdminNotes && !selectedApplication.admin_notes"
              class="notes-empty"
            >
              <p>No admin notes yet. Click "Add Notes" to create one.</p>
            </div>

            <div v-if="editingAdminNotes" class="notes-editor">
              <textarea
                v-model="adminNotesText"
                placeholder="Enter admin notes (private, visible only to admins)..."
                rows="6"
                class="notes-textarea"
              ></textarea>
              <div class="notes-actions">
                <button
                  @click="cancelEditingAdminNotes"
                  class="btn-cancel"
                  :disabled="savingAdminNotes"
                >
                  Cancel
                </button>
                <button
                  @click="saveAdminNotes"
                  class="btn-save"
                  :disabled="savingAdminNotes"
                >
                  {{ savingAdminNotes ? "Saving..." : "Save Notes" }}
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Delete User Confirmation Modal -->
    <Teleport to="body">
      <div
        v-if="showDeleteUserModal && userToDelete"
        class="modal-overlay"
        @click="closeDeleteUserModal"
      >
        <div class="modal-content confirmation-modal" @click.stop>
          <div class="modal-header">
            <h2><span class="accent">//</span> Confirm Deletion</h2>
            <button @click="closeDeleteUserModal" class="close-btn">×</button>
          </div>
          <div class="modal-body">
            <div class="warning-box">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none">
                <path
                  d="M12 9v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                />
              </svg>
              <h3>Delete User Account</h3>
              <p>
                Are you sure you want to delete user
                <strong>{{ userToDelete.email }}</strong
                >?
              </p>
              <p class="warning-text">
                This action cannot be undone. All associated data including
                profile, applications, and job postings will be permanently
                deleted.
              </p>
            </div>
          </div>
          <div class="modal-footer">
            <button
              @click="closeDeleteUserModal"
              class="btn-cancel"
              :disabled="deleting"
            >
              Cancel
            </button>
            <button
              @click="confirmDeleteUser"
              class="btn-delete"
              :disabled="deleting"
            >
              {{ deleting ? "Deleting..." : "Delete User" }}
            </button>
          </div>
        </div>
      </div>
    </Teleport>

    <!-- Delete Company Confirmation Modal -->
    <Teleport to="body">
      <div
        v-if="showDeleteCompanyModal && companyToDelete"
        class="modal-overlay"
        @click="closeDeleteCompanyModal"
      >
        <div class="modal-content confirmation-modal" @click.stop>
          <div class="modal-header">
            <h2><span class="accent">//</span> Confirm Deletion</h2>
            <button @click="closeDeleteCompanyModal" class="close-btn">
              ×
            </button>
          </div>
          <div class="modal-body">
            <div class="warning-box">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none">
                <path
                  d="M12 9v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                />
              </svg>
              <h3>Delete Company</h3>
              <p>
                Are you sure you want to delete company
                <strong>{{ companyToDelete.name }}</strong
                >?
              </p>
              <p class="warning-text">
                This action cannot be undone. All associated data including job
                postings and user account will be permanently deleted.
              </p>
            </div>
          </div>
          <div class="modal-footer">
            <button
              @click="closeDeleteCompanyModal"
              class="btn-cancel"
              :disabled="deleting"
            >
              Cancel
            </button>
            <button
              @click="confirmDeleteCompany"
              class="btn-delete"
              :disabled="deleting"
            >
              {{ deleting ? "Deleting..." : "Delete Company" }}
            </button>
          </div>
        </div>
      </div>
    </Teleport>
  </div>
</template>

<style scoped>
@import url("https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&display=swap");

.loading-screen {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: #0a0e1a;
  color: #00d9ff;
  font-family: "JetBrains Mono", monospace;
}

.loading-spinner {
  width: 50px;
  height: 50px;
  border: 3px solid rgba(0, 217, 255, 0.2);
  border-top-color: #00d9ff;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin-bottom: 1rem;
  box-shadow: 0 0 20px rgba(0, 217, 255, 0.3);
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.loading-screen p {
  font-size: 0.9rem;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  opacity: 0.8;
}

* {
  box-sizing: border-box;
}

.admin-dashboard {
  min-height: 100vh;
  background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 100%);
  color: #e0e6ed;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  padding: 0;
  position: relative;
}

.admin-dashboard::before {
  content: "";
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background:
    linear-gradient(90deg, rgba(0, 255, 255, 0.03) 1px, transparent 1px),
    linear-gradient(rgba(0, 255, 255, 0.03) 1px, transparent 1px);
  background-size: 50px 50px;
  pointer-events: none;
  z-index: 0;
}

/* Header */
.dash-header {
  background: rgba(10, 14, 39, 0.8);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(0, 255, 255, 0.2);
  padding: 2rem 3rem;
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-content {
  max-width: 1400px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 1.5rem;
}

.header-title h1 {
  font-family: "JetBrains Mono", monospace;
  font-size: 2rem;
  font-weight: 700;
  margin: 0;
  letter-spacing: -1px;
  color: #ffffff;
}

.accent {
  color: #00ffff;
  text-shadow: 0 0 20px rgba(0, 255, 255, 0.5);
}

.system-status {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.75rem;
  margin: 0.5rem 0 0 0;
  color: #00ffaa;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.status-dot {
  width: 8px;
  height: 8px;
  background: #00ffaa;
  border-radius: 50%;
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}

.header-actions {
  display: flex;
  gap: 0.5rem;
}

.header-user {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  margin-left: auto;
}

.user-info {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.25rem;
}

.user-email {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.85rem;
  color: #e0e6ed;
}

.user-role {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.65rem;
  color: #00ffff;
  letter-spacing: 1px;
}

.logout-btn {
  font-family: "JetBrains Mono", monospace;
  padding: 0.75rem 1.25rem;
  background: rgba(255, 80, 80, 0.1);
  border: 1px solid rgba(255, 80, 80, 0.3);
  color: #ff5050;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.75rem;
  font-weight: 500;
  letter-spacing: 1px;
}

.logout-btn:hover {
  background: rgba(255, 80, 80, 0.2);
  border-color: #ff5050;
  transform: translateX(-2px);
  box-shadow: 0 0 20px rgba(255, 80, 80, 0.2);
}

.logout-btn svg {
  width: 18px;
  height: 18px;
}

.tab-btn {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.75rem;
  font-weight: 500;
  padding: 0.75rem 1.5rem;
  background: transparent;
  border: 1px solid rgba(0, 255, 255, 0.2);
  color: #8892a6;
  cursor: pointer;
  transition: all 0.3s ease;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.tab-btn:hover {
  background: rgba(0, 255, 255, 0.05);
  border-color: rgba(0, 255, 255, 0.4);
  color: #00ffff;
}

.tab-btn.active {
  background: rgba(0, 255, 255, 0.1);
  border-color: #00ffff;
  color: #00ffff;
  box-shadow: 0 0 20px rgba(0, 255, 255, 0.2);
}

/* Overview Section */
.overview-section {
  max-width: 1400px;
  margin: 0 auto;
  padding: 3rem;
  position: relative;
  z-index: 1;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 4rem;
}

.stat-card {
  background: rgba(26, 31, 58, 0.6);
  backdrop-filter: blur(10px);
  padding: 2rem;
  border: 1px solid rgba(0, 255, 255, 0.1);
  position: relative;
  overflow: hidden;
  animation: slideUp 0.6s ease-out forwards;
  opacity: 0;
  transform: translateY(20px);
}

@keyframes slideUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.stat-card::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 2px;
  background: linear-gradient(90deg, transparent, #00ffff, transparent);
  animation: scanline 3s linear infinite;
}

@keyframes scanline {
  0% {
    transform: translateX(-100%);
  }
  100% {
    transform: translateX(100%);
  }
}

.stat-card.featured {
  border-color: rgba(0, 255, 255, 0.3);
  background: rgba(0, 255, 255, 0.05);
}

.stat-label {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.7rem;
  color: #00ffff;
  letter-spacing: 2px;
  margin-bottom: 1rem;
}

.stat-value {
  font-family: "JetBrains Mono", monospace;
  font-size: 3rem;
  font-weight: 700;
  color: #ffffff;
  line-height: 1;
  margin-bottom: 0.5rem;
}

.stat-sublabel {
  font-size: 0.85rem;
  color: #8892a6;
  margin-bottom: 1rem;
}

.stat-bar {
  height: 4px;
  background: rgba(136, 146, 166, 0.2);
  margin-top: 1rem;
  position: relative;
  overflow: hidden;
}

.stat-bar::after {
  content: "";
  position: absolute;
  left: 0;
  top: 0;
  height: 100%;
  width: 70%;
  background: linear-gradient(90deg, transparent, #00ffff);
  animation: progress 2s ease-in-out;
}

.accent-bar::after {
  background: linear-gradient(90deg, transparent, #00ffaa);
}

@keyframes progress {
  from {
    width: 0;
  }
}

/* Quick Actions */
.quick-actions {
  margin-top: 3rem;
}

.quick-actions h2 {
  font-family: "JetBrains Mono", monospace;
  font-size: 1.5rem;
  margin-bottom: 1.5rem;
  color: #ffffff;
}

.action-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
}

.action-card {
  background: rgba(26, 31, 58, 0.6);
  backdrop-filter: blur(10px);
  padding: 2rem;
  border: 1px solid rgba(0, 255, 255, 0.1);
  cursor: pointer;
  transition: all 0.3s ease;
  text-align: left;
}

.action-card:hover {
  border-color: #00ffff;
  background: rgba(0, 255, 255, 0.05);
  transform: translateY(-4px);
  box-shadow: 0 10px 30px rgba(0, 255, 255, 0.2);
}

.action-icon {
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.icon-svg {
  color: #00ffff;
  transition: all 0.3s ease;
}

.action-card:hover .icon-svg {
  transform: scale(1.1);
  filter: drop-shadow(0 0 8px rgba(0, 255, 255, 0.6));
}

.icon-svg .icon-part-1 {
  animation: iconPulse1 3s ease-in-out infinite;
}

.icon-svg .icon-part-2 {
  animation: iconPulse2 3s ease-in-out infinite;
  animation-delay: 0.2s;
}

.icon-svg .icon-part-3 {
  animation: iconPulse3 3s ease-in-out infinite;
  animation-delay: 0.4s;
}

.icon-svg .icon-part-4 {
  animation: iconPulse2 3s ease-in-out infinite;
  animation-delay: 0.6s;
}

.icon-svg .icon-part-5 {
  animation: iconPulse1 3s ease-in-out infinite;
  animation-delay: 0.8s;
}

@keyframes iconPulse1 {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}

@keyframes iconPulse2 {
  0%,
  100% {
    opacity: 0.7;
  }
  50% {
    opacity: 1;
  }
}

@keyframes iconPulse3 {
  0%,
  100% {
    opacity: 0.6;
    transform: translateY(0);
  }
  50% {
    opacity: 1;
    transform: translateY(-2px);
  }
}

.action-card:hover .icon-svg .icon-part-1,
.action-card:hover .icon-svg .icon-part-2,
.action-card:hover .icon-svg .icon-part-3,
.action-card:hover .icon-svg .icon-part-4,
.action-card:hover .icon-svg .icon-part-5 {
  animation-duration: 1.5s;
}

.action-title {
  font-family: "JetBrains Mono", monospace;
  font-size: 1.1rem;
  font-weight: 600;
  color: #ffffff;
  margin-bottom: 0.5rem;
}

.action-desc {
  font-size: 0.9rem;
  color: #8892a6;
  line-height: 1.5;
}

/* Content Section */
.content-section {
  max-width: 1400px;
  margin: 0 auto;
  padding: 3rem;
  position: relative;
  z-index: 1;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  flex-wrap: wrap;
  gap: 1rem;
}

.section-header h2 {
  font-family: "JetBrains Mono", monospace;
  font-size: 1.5rem;
  color: #ffffff;
  margin: 0;
}

.filters {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.search-input,
.filter-select {
  font-family: "JetBrains Mono", monospace;
  padding: 0.75rem 1rem;
  background: rgba(26, 31, 58, 0.6);
  border: 1px solid rgba(0, 255, 255, 0.2);
  color: #e0e6ed;
  font-size: 0.85rem;
  outline: none;
  transition: all 0.3s ease;
}

.search-input {
  min-width: 250px;
}

.search-input:focus,
.filter-select:focus {
  border-color: #00ffff;
  box-shadow: 0 0 10px rgba(0, 255, 255, 0.2);
}

.refresh-btn {
  font-family: "JetBrains Mono", monospace;
  padding: 0.75rem 1.5rem;
  background: rgba(0, 255, 255, 0.1);
  border: 1px solid #00ffff;
  color: #00ffff;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 0.85rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.refresh-btn:hover {
  background: rgba(0, 255, 255, 0.2);
  box-shadow: 0 0 15px rgba(0, 255, 255, 0.3);
}

.refresh-btn:active {
  transform: scale(0.95);
}

.refresh-icon {
  width: 18px;
  height: 18px;
  fill: currentColor;
  transition: transform 0.3s ease;
}

.refresh-btn.refreshing .refresh-icon {
  animation: refresh-spin 0.8s ease-in-out;
}

@keyframes refresh-spin {
  0% {
    transform: rotate(0deg);
  }
  100% {
    transform: rotate(360deg);
  }
}

.refresh-btn.refreshing {
  pointer-events: none;
  opacity: 0.7;
}

/* Data Table */
.data-table {
  background: rgba(26, 31, 58, 0.4);
  border: 1px solid rgba(0, 255, 255, 0.1);
  overflow: hidden;
}

.table-header {
  display: grid;
  grid-template-columns: 60px 2fr 1fr 120px 280px;
  gap: 1rem;
  padding: 1rem 1.5rem;
  background: rgba(0, 255, 255, 0.05);
  border-bottom: 1px solid rgba(0, 255, 255, 0.2);
  font-family: "JetBrains Mono", monospace;
  font-size: 0.7rem;
  font-weight: 600;
  color: #00ffff;
  letter-spacing: 1px;
}

.table-row {
  display: grid;
  grid-template-columns: 60px 2fr 1fr 120px 280px;
  gap: 1rem;
  padding: 1.5rem 1.5rem;
  border-bottom: 1px solid rgba(0, 255, 255, 0.05);
  transition: all 0.2s ease;
  align-items: center;
}

.table-row:hover {
  background: rgba(0, 255, 255, 0.03);
}

.col-id {
  font-family: "JetBrains Mono", monospace;
  color: #8892a6;
  font-size: 0.85rem;
}

.col-email {
  font-size: 0.9rem;
  color: #e0e6ed;
}

.col-actions {
  display: flex;
  gap: 0.5rem;
  align-items: center;
}

.role-badge {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.7rem;
  padding: 0.4rem 0.8rem;
  border-radius: 2px;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-weight: 500;
}

.role-badge.student {
  background: rgba(0, 150, 255, 0.2);
  color: #4da6ff;
  border: 1px solid rgba(0, 150, 255, 0.3);
}

.role-badge.company {
  background: rgba(255, 150, 0, 0.2);
  color: #ffaa4d;
  border: 1px solid rgba(255, 150, 0, 0.3);
}

.role-badge.admin {
  background: rgba(255, 0, 100, 0.2);
  color: #ff4d80;
  border: 1px solid rgba(255, 0, 100, 0.3);
}

.status-badge {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.7rem;
  padding: 0.4rem 0.8rem;
  border-radius: 2px;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-weight: 500;
}

.status-badge.active,
.status-badge.accepted {
  background: rgba(0, 255, 170, 0.2);
  color: #00ffaa;
  border: 1px solid rgba(0, 255, 170, 0.3);
}

.status-badge.inactive,
.status-badge.rejected {
  background: rgba(255, 80, 80, 0.2);
  color: #ff5050;
  border: 1px solid rgba(255, 80, 80, 0.3);
}

.status-badge.pending {
  background: rgba(255, 200, 0, 0.2);
  color: #ffc800;
  border: 1px solid rgba(255, 200, 0, 0.3);
}

.status-badge.reviewed,
.status-badge.shortlisted {
  background: rgba(0, 200, 255, 0.2);
  color: #00c8ff;
  border: 1px solid rgba(0, 200, 255, 0.3);
}

.action-btn {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.7rem;
  padding: 0.5rem 0.75rem;
  border: 1px solid;
  background: transparent;
  cursor: pointer;
  transition: all 0.2s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  border-radius: 3px;
  white-space: nowrap;
  flex: 1;
}

.action-btn.activate {
  border-color: rgba(0, 255, 170, 0.5);
  color: #00ffaa;
}

.action-btn.activate:hover {
  background: rgba(0, 255, 170, 0.15);
  border-color: #00ffaa;
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(0, 255, 170, 0.2);
}

.action-btn.deactivate {
  border-color: rgba(255, 80, 80, 0.5);
  color: #ff5050;
}

.action-btn.deactivate:hover {
  background: rgba(255, 80, 80, 0.15);
  border-color: #ff5050;
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(255, 80, 80, 0.2);
}

/* Jobs Grid */
.jobs-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 1.5rem;
}

.job-card {
  background: rgba(26, 31, 58, 0.6);
  backdrop-filter: blur(10px);
  padding: 1.5rem;
  border: 1px solid rgba(0, 255, 255, 0.1);
  transition: all 0.3s ease;
}

.job-card:hover {
  border-color: rgba(0, 255, 255, 0.3);
  transform: translateY(-4px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
}

.job-header {
  display: flex;
  justify-content: space-between;
  align-items: start;
  margin-bottom: 1rem;
  gap: 1rem;
}

.job-header h3 {
  font-size: 1.1rem;
  color: #ffffff;
  margin: 0;
  flex: 1;
}

.job-status {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.65rem;
  padding: 0.3rem 0.6rem;
  border-radius: 2px;
  letter-spacing: 1px;
  white-space: nowrap;
}

.job-status.active {
  background: rgba(0, 255, 170, 0.2);
  color: #00ffaa;
  border: 1px solid rgba(0, 255, 170, 0.3);
}

.job-status.inactive {
  background: rgba(136, 146, 166, 0.2);
  color: #8892a6;
  border: 1px solid rgba(136, 146, 166, 0.3);
}

.job-company {
  font-size: 0.9rem;
  color: #00ffff;
  margin-bottom: 1rem;
}

.job-details {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1rem;
  padding: 1rem 0;
  border-top: 1px solid rgba(0, 255, 255, 0.1);
  border-bottom: 1px solid rgba(0, 255, 255, 0.1);
}

.job-detail {
  font-size: 0.85rem;
  color: #8892a6;
}

.job-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.8rem;
}

.job-type {
  font-family: "JetBrains Mono", monospace;
  color: #00ffff;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.job-apps {
  color: #8892a6;
}

/* Companies Grid */
.companies-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 1.5rem;
  animation: fadeInUp 0.6s ease-out;
}

.company-card {
  background: rgba(10, 14, 39, 0.6);
  border: 1px solid rgba(0, 255, 255, 0.2);
  border-radius: 4px;
  padding: 1.5rem;
  transition: all 0.3s ease;
}

.company-card:hover {
  border-color: #00ffff;
  box-shadow: 0 0 20px rgba(0, 255, 255, 0.1);
  transform: translateY(-2px);
}

.company-header {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.5rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid rgba(0, 255, 255, 0.1);
}

.company-logo-box {
  width: 60px;
  height: 60px;
  background: rgba(10, 15, 30, 0.9);
  border: 2px solid #00ffff;
  border-radius: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: "JetBrains Mono", monospace;
  font-size: 1.5rem;
  font-weight: 700;
  color: #00ffff;
  flex-shrink: 0;
  position: relative;
  overflow: hidden;

  /* Scanline effect */
  background-image: repeating-linear-gradient(
    0deg,
    rgba(0, 255, 255, 0.03) 0px,
    transparent 1px,
    transparent 2px,
    rgba(0, 255, 255, 0.03) 3px
  );

  text-shadow:
    0 0 8px rgba(0, 255, 255, 0.6),
    0 0 2px rgba(0, 255, 255, 0.9);

  transition: all 0.3s ease;
}

.company-logo-box::before {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    180deg,
    transparent 0%,
    rgba(0, 255, 255, 0.05) 50%,
    transparent 100%
  );
  pointer-events: none;
}

.company-logo-box:hover {
  border-color: #00ffff;
  box-shadow:
    0 0 12px rgba(0, 255, 255, 0.4),
    inset 0 0 12px rgba(0, 255, 255, 0.1);
  text-shadow:
    0 0 12px rgba(0, 255, 255, 0.8),
    0 0 4px rgba(0, 255, 255, 1);
}

.company-info {
  flex: 1;
  min-width: 0;
}

.company-name {
  font-size: 1.1rem;
  font-weight: 700;
  color: #ffffff;
  margin: 0 0 0.25rem 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.company-email {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.8rem;
  color: #8892a6;
  margin: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.verification-badge {
  flex-shrink: 0;
}

.verification-badge span {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.65rem;
  padding: 0.4rem 0.8rem;
  border-radius: 2px;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
}

.verification-badge .verified {
  background: rgba(0, 255, 170, 0.2);
  color: #00ffaa;
  border: 1px solid rgba(0, 255, 170, 0.3);
}

.verification-badge .pending {
  background: rgba(255, 200, 0, 0.2);
  color: #ffc800;
  border: 1px solid rgba(255, 200, 0, 0.3);
}

.company-details {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
}

.detail-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  font-size: 0.85rem;
}

.detail-label {
  font-family: "JetBrains Mono", monospace;
  color: #00ffff;
  font-weight: 600;
  flex-shrink: 0;
}

.detail-value {
  color: #e0e6ed;
  text-align: right;
}

.detail-link {
  color: #4da6ff;
  text-decoration: none;
  text-align: right;
  word-break: break-all;
}

.detail-link:hover {
  text-decoration: underline;
  color: #00ffff;
}

.company-actions {
  display: flex;
  gap: 0.75rem;
}

.verify-btn,
.unverify-btn {
  flex: 1;
  font-family: "JetBrains Mono", monospace;
  padding: 0.75rem 1rem;
  border: none;
  border-radius: 2px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 1px;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.verify-btn {
  background: rgba(0, 255, 170, 0.2);
  color: #00ffaa;
  border: 1px solid rgba(0, 255, 170, 0.3);
}

.verify-btn:hover {
  background: rgba(0, 255, 170, 0.3);
  box-shadow: 0 0 15px rgba(0, 255, 170, 0.3);
}

.unverify-btn {
  background: rgba(255, 80, 80, 0.2);
  color: #ff5050;
  border: 1px solid rgba(255, 80, 80, 0.3);
}

.unverify-btn:hover {
  background: rgba(255, 80, 80, 0.3);
  box-shadow: 0 0 15px rgba(255, 80, 80, 0.3);
}

/* Empty State */
.empty-state {
  padding: 4rem 2rem;
  text-align: center;
  color: #8892a6;
  font-family: "JetBrains Mono", monospace;
}

/* Clickable Elements */
.clickable {
  cursor: pointer;
  transition: all 0.3s ease;
}

.table-row.clickable:hover {
  background: rgba(0, 255, 255, 0.05);
  transform: translateX(4px);
}

.company-card.clickable:hover {
  transform: translateY(-4px);
  border-color: #00ffff;
  box-shadow: 0 0 25px rgba(0, 255, 255, 0.15);
}

.job-card.clickable:hover {
  transform: translateY(-4px);
  border-color: #00ffff;
  box-shadow: 0 0 25px rgba(0, 255, 255, 0.15);
}

.company-preview {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  margin-bottom: 1rem;
}

.company-click-hint {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.7rem;
  color: #00ffff;
  text-align: center;
  padding: 0.75rem;
  border-top: 1px solid rgba(0, 255, 255, 0.2);
  margin-top: 0.5rem;
  opacity: 0.7;
  transition: all 0.2s ease;
}

.company-card:hover .company-click-hint {
  opacity: 1;
  color: #00ffff;
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.85);
  backdrop-filter: blur(8px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 2rem;
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.modal-content {
  background: rgba(10, 14, 39, 0.95);
  border: 2px solid rgba(0, 255, 255, 0.3);
  border-radius: 8px;
  max-width: 700px;
  width: 100%;
  max-height: 90vh;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  animation: slideUp 0.3s ease-out;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem 2rem;
  border-bottom: 1px solid rgba(0, 255, 255, 0.2);
  background: rgba(0, 0, 0, 0.3);
}

.modal-header h2 {
  font-family: "JetBrains Mono", monospace;
  font-size: 1.25rem;
  color: #ffffff;
  margin: 0;
}

.modal-header .accent {
  color: #00ffff;
}

.close-btn {
  background: transparent;
  border: none;
  color: #8892a6;
  font-size: 2rem;
  line-height: 1;
  cursor: pointer;
  padding: 0;
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
  border-radius: 4px;
}

.close-btn:hover {
  background: rgba(255, 80, 80, 0.2);
  color: #ff5050;
}

.modal-body {
  padding: 2rem;
  overflow-y: auto;
  flex: 1;
}

.detail-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.25rem;
  margin-bottom: 1.5rem;
}

.detail-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding: 1rem;
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(0, 255, 255, 0.1);
  border-radius: 4px;
}

.detail-item .detail-label {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.7rem;
  color: #00ffff;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-weight: 600;
}

.detail-item .detail-value {
  color: #e0e6ed;
  font-size: 0.9rem;
  word-break: break-word;
}

.detail-item .detail-link {
  color: #4da6ff;
  text-decoration: none;
  font-size: 0.9rem;
  word-break: break-all;
}

.detail-item .detail-link:hover {
  text-decoration: underline;
  color: #00ffff;
}

.profile-section {
  margin-top: 2rem;
  padding-top: 2rem;
  border-top: 1px solid rgba(0, 255, 255, 0.2);
}

.profile-section h3 {
  font-family: "JetBrains Mono", monospace;
  font-size: 1.1rem;
  color: #ffffff;
  margin: 0 0 1.5rem 0;
}

.profile-section .accent {
  color: #00ffff;
}

.company-detail-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(0, 255, 255, 0.2);
  border-radius: 6px;
}

.company-logo-box-large {
  width: 80px;
  height: 80px;
  background: rgba(10, 15, 30, 0.9);
  border: 2px solid #00ffff;
  border-radius: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: "JetBrains Mono", monospace;
  font-size: 2rem;
  font-weight: 700;
  color: #00ffff;
  flex-shrink: 0;
  position: relative;
  overflow: hidden;

  /* Scanline effect */
  background-image: repeating-linear-gradient(
    0deg,
    rgba(0, 255, 255, 0.03) 0px,
    transparent 1px,
    transparent 2px,
    rgba(0, 255, 255, 0.03) 3px
  );

  text-shadow:
    0 0 10px rgba(0, 255, 255, 0.6),
    0 0 3px rgba(0, 255, 255, 0.9);

  transition: all 0.3s ease;
}

.company-logo-box-large::before {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    180deg,
    transparent 0%,
    rgba(0, 255, 255, 0.05) 50%,
    transparent 100%
  );
  pointer-events: none;
}

.company-logo-box-large:hover {
  border-color: #00ffff;
  box-shadow:
    0 0 16px rgba(0, 255, 255, 0.5),
    inset 0 0 16px rgba(0, 255, 255, 0.1);
  text-shadow:
    0 0 14px rgba(0, 255, 255, 0.9),
    0 0 6px rgba(0, 255, 255, 1);
}

.company-detail-header h3 {
  font-size: 1.5rem;
  color: #ffffff;
  margin: 0 0 0.5rem 0;
}

.description-section {
  margin-top: 2rem;
  padding: 1.5rem;
  background: rgba(0, 0, 0, 0.2);
  border: 1px solid rgba(0, 255, 255, 0.1);
  border-radius: 6px;
}

.description-section h4 {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.9rem;
  color: #00ffff;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin: 0 0 1rem 0;
}

.description-section p {
  color: #e0e6ed;
  line-height: 1.7;
  margin: 0;
}

.modal-footer {
  padding: 1.5rem 2rem;
  border-top: 1px solid rgba(0, 255, 255, 0.2);
  background: rgba(0, 0, 0, 0.3);
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
}

.modal-footer .verify-btn,
.modal-footer .unverify-btn,
.modal-footer .action-btn {
  padding: 0.75rem 1.5rem;
  font-size: 0.8rem;
}

/* Admin Notes Section */
.admin-notes-section {
  background: linear-gradient(
    135deg,
    rgba(0, 255, 255, 0.05) 0%,
    rgba(0, 150, 255, 0.05) 100%
  );
  border: 2px solid rgba(0, 255, 255, 0.2);
}

.admin-notes-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.admin-notes-header h4 {
  margin: 0;
}

.edit-notes-btn {
  padding: 0.5rem 1rem;
  background: rgba(0, 255, 255, 0.1);
  border: 1px solid rgba(0, 255, 255, 0.3);
  color: #00ffff;
  font-family: "JetBrains Mono", monospace;
  font-size: 0.8rem;
  font-weight: 500;
  cursor: pointer;
  border-radius: 4px;
  transition: all 0.2s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.edit-notes-btn:hover {
  background: rgba(0, 255, 255, 0.2);
  border-color: #00ffff;
  transform: translateY(-1px);
}

.notes-display p {
  white-space: pre-wrap;
  color: #e0e6ed;
  line-height: 1.7;
}

.notes-empty {
  padding: 2rem;
  text-align: center;
  color: rgba(224, 230, 237, 0.5);
  font-style: italic;
}

.notes-empty p {
  margin: 0;
}

.notes-editor {
  margin-top: 1rem;
}

.notes-textarea {
  width: 100%;
  padding: 1rem;
  background: rgba(0, 0, 0, 0.3);
  border: 1px solid rgba(0, 255, 255, 0.2);
  border-radius: 4px;
  color: #e0e6ed;
  font-family: inherit;
  font-size: 0.95rem;
  line-height: 1.6;
  resize: vertical;
  transition: all 0.2s ease;
}

.notes-textarea:focus {
  outline: none;
  border-color: #00ffff;
  background: rgba(0, 0, 0, 0.4);
  box-shadow: 0 0 0 3px rgba(0, 255, 255, 0.1);
}

.notes-textarea::placeholder {
  color: rgba(224, 230, 237, 0.4);
}

.notes-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1rem;
}

.btn-cancel,
.btn-save {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 4px;
  font-family: "JetBrains Mono", monospace;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.btn-cancel {
  background: rgba(255, 255, 255, 0.05);
  color: rgba(224, 230, 237, 0.7);
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.btn-cancel:hover:not(:disabled) {
  background: rgba(255, 255, 255, 0.1);
  color: #e0e6ed;
  transform: translateY(-1px);
}

.btn-save {
  background: linear-gradient(135deg, #00d9ff 0%, #00a3cc 100%);
  color: #0a0e1a;
  border: 1px solid rgba(0, 255, 255, 0.3);
  box-shadow: 0 2px 8px rgba(0, 217, 255, 0.3);
}

.btn-save:hover:not(:disabled) {
  background: linear-gradient(135deg, #00ffff 0%, #00d9ff 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(0, 217, 255, 0.4);
}

.btn-cancel:disabled,
.btn-save:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

/* Delete Button Styles */
.action-btn.delete {
  background: rgba(255, 59, 92, 0.1);
  color: #ff3b5c;
  border-color: rgba(255, 59, 92, 0.3);
}

.action-btn.delete:hover {
  background: rgba(255, 59, 92, 0.2);
  border-color: #ff3b5c;
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(255, 59, 92, 0.2);
}

.action-btn.delete.compact {
  padding: 0.5rem 1rem;
  font-size: 0.8rem;
  width: 100%;
}

/* Company Actions */
.company-actions {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid rgba(0, 255, 255, 0.1);
}

/* Confirmation Modal */
.confirmation-modal {
  max-width: 550px;
}

.warning-box {
  text-align: center;
  padding: 2rem;
  background: rgba(255, 59, 92, 0.05);
  border: 2px solid rgba(255, 59, 92, 0.2);
  border-radius: 8px;
}

.warning-box svg {
  color: #ff3b5c;
  margin-bottom: 1.5rem;
}

.warning-box h3 {
  font-family: "JetBrains Mono", monospace;
  font-size: 1.2rem;
  color: #ff3b5c;
  margin: 0 0 1rem 0;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.warning-box p {
  color: #e0e6ed;
  line-height: 1.6;
  margin: 0.5rem 0;
}

.warning-box strong {
  color: #00ffff;
  font-weight: 600;
}

.warning-text {
  font-size: 0.9rem;
  color: rgba(224, 230, 237, 0.7);
  margin-top: 1rem !important;
}

.btn-delete {
  padding: 0.75rem 1.5rem;
  background: linear-gradient(135deg, #ff3b5c 0%, #cc2e48 100%);
  border: 1px solid rgba(255, 59, 92, 0.5);
  color: #ffffff;
  font-family: "JetBrains Mono", monospace;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  border-radius: 4px;
  transition: all 0.2s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 8px rgba(255, 59, 92, 0.3);
}

.btn-delete:hover:not(:disabled) {
  background: linear-gradient(135deg, #ff5070 0%, #ff3b5c 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(255, 59, 92, 0.4);
}

.btn-delete:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

/* Responsive */
@media (max-width: 1024px) {
  .header-content {
    flex-direction: column;
    align-items: start;
  }

  .header-user {
    width: 100%;
    justify-content: space-between;
    margin-left: 0;
  }

  .table-header,
  .table-row {
    grid-template-columns: 50px 1.5fr 1fr 100px 220px;
    font-size: 0.8rem;
  }
}

@media (max-width: 768px) {
  .dash-header {
    padding: 1.5rem;
  }

  .header-actions {
    width: 100%;
    flex-wrap: wrap;
  }

  .tab-btn {
    flex: 1;
    min-width: calc(50% - 0.25rem);
  }

  .user-info {
    align-items: flex-start;
  }

  .logout-btn {
    padding: 0.5rem 1rem;
    font-size: 0.7rem;
  }

  .overview-section,
  .content-section {
    padding: 1.5rem;
  }

  .stats-grid {
    grid-template-columns: 1fr;
  }

  .action-grid {
    grid-template-columns: 1fr;
  }

  .jobs-grid {
    grid-template-columns: 1fr;
  }

  .companies-grid {
    grid-template-columns: 1fr;
  }

  .data-table {
    overflow-x: auto;
  }

  .modal-overlay {
    padding: 1rem;
  }

  .modal-content {
    max-height: 95vh;
  }

  .modal-header,
  .modal-footer {
    padding: 1rem 1.5rem;
  }

  .modal-body {
    padding: 1.5rem;
  }

  .detail-grid {
    grid-template-columns: 1fr;
  }

  .company-detail-header {
    flex-direction: column;
    align-items: flex-start;
    text-align: left;
  }
}
</style>
