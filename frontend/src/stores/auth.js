import { defineStore } from "pinia";
import { ref, computed } from "vue";
import api from "@/services/api";

export const useAuthStore = defineStore("auth", () => {
  // State
  const user = ref(null);
  const token = ref(localStorage.getItem("token") || null);
  const loading = ref(false);
  const error = ref(null);
  const initialized = ref(false);

  // Getters
  const isAuthenticated = computed(() => !!token.value);
  const userRole = computed(() => user.value?.role || null);

  // Actions
  const login = async (credentials) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.post("/api/auth/login", credentials);

      token.value = response.data.token;
      user.value = response.data.user;

      localStorage.setItem("token", token.value);
      api.setAuthToken(token.value);

      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Login failed";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const register = async (userData) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.post("/api/auth/register", userData);

      token.value = response.data.token;
      user.value = response.data.user;

      localStorage.setItem("token", token.value);
      api.setAuthToken(token.value);

      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Registration failed";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const logout = async () => {
    try {
      await api.post("/api/auth/logout");
    } catch (err) {
      console.error("Logout error:", err);
    } finally {
      user.value = null;
      token.value = null;
      localStorage.removeItem("token");
      api.setAuthToken(null);
    }
  };

  const fetchUser = async () => {
    try {
      loading.value = true;
      const response = await api.get("/api/auth/me");
      user.value = response.data.user;
      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Failed to fetch user";
      // Don't logout on fetch failure - could be network issue
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const initializeAuth = async () => {
    // If we have a token but no user, fetch user data
    if (token.value && !user.value) {
      try {
        await fetchUser();
      } catch (err) {
        // If user fetch fails (invalid token, etc), clear auth
        console.error("Failed to initialize auth:", err);
        token.value = null;
        localStorage.removeItem("token");
        api.setAuthToken(null);
      } finally {
        initialized.value = true;
      }
    } else {
      initialized.value = true;
    }
  };

  const updateProfile = async (profileData) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.put("/api/auth/profile", profileData);
      user.value = response.data;
      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Profile update failed";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  // Initialize auth token if exists
  if (token.value) {
    api.setAuthToken(token.value);
  }

  return {
    user,
    token,
    loading,
    error,
    initialized,
    isAuthenticated,
    userRole,
    login,
    register,
    logout,
    fetchUser,
    initializeAuth,
    updateProfile,
  };
});
