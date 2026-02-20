import { createRouter, createWebHistory } from "vue-router";
import { useAuthStore } from "@/stores/auth";

// Views
import Home from "@/views/Home.vue";
import Login from "@/views/Login.vue";
import Register from "@/views/Register.vue";
import Dashboard from "@/views/Dashboard.vue";
import CompanyDashboard from "@/views/CompanyDashboard.vue";
import StudentProfile from "@/views/StudentProfile.vue";
import CompanyProfile from "@/views/CompanyProfile.vue";
import Jobs from "@/views/Jobs.vue";
import JobDetails from "@/views/JobDetails.vue";
import PostJob from "@/views/PostJob.vue";
import Applications from "@/views/Applications.vue";
import AdminDashboard from "@/views/AdminDashboard.vue";

const routes = [
  {
    path: "/",
    name: "Home",
    component: Home,
  },
  {
    path: "/login",
    name: "Login",
    component: Login,
    meta: { guest: true },
  },
  {
    path: "/register",
    name: "Register",
    component: Register,
    meta: { guest: true },
  },
  {
    path: "/dashboard",
    name: "Dashboard",
    component: Dashboard,
    meta: { requiresAuth: true },
  },
  {
    path: "/company/dashboard",
    name: "CompanyDashboard",
    component: CompanyDashboard,
    meta: { requiresAuth: true, role: "company" },
  },
  {
    path: "/student/profile",
    name: "StudentProfile",
    component: StudentProfile,
    meta: { requiresAuth: true, role: "student" },
  },
  {
    path: "/company/profile",
    name: "CompanyProfile",
    component: CompanyProfile,
    meta: { requiresAuth: true, role: "company" },
  },
  {
    path: "/jobs",
    name: "Jobs",
    component: Jobs,
    meta: { requiresAuth: true },
  },
  {
    path: "/jobs/new",
    name: "PostJob",
    component: PostJob,
    meta: { requiresAuth: true, role: "company" },
  },
  {
    path: "/jobs/:id/edit",
    name: "EditJob",
    component: PostJob,
    meta: { requiresAuth: true, role: "company" },
  },
  {
    path: "/jobs/:id",
    name: "JobDetails",
    component: JobDetails,
    meta: { requiresAuth: true },
  },
  {
    path: "/applications",
    name: "Applications",
    component: Applications,
    meta: { requiresAuth: true },
  },
  {
    path: "/admin",
    name: "AdminDashboard",
    component: AdminDashboard,
    meta: { requiresAuth: true, role: "admin" },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// Navigation guard
router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore();

  // Initialize auth on first navigation
  if (!authStore.initialized) {
    await authStore.initializeAuth();
  }

  const requiresAuth = to.matched.some((record) => record.meta.requiresAuth);
  const isGuest = to.matched.some((record) => record.meta.guest);
  const requiredRole = to.meta.role;

  if (requiresAuth && !authStore.isAuthenticated) {
    next("/login");
  } else if (isGuest && authStore.isAuthenticated) {
    next("/dashboard");
  } else if (requiredRole && authStore.user?.role !== requiredRole) {
    next("/dashboard");
  } else {
    next();
  }
});

export default router;
