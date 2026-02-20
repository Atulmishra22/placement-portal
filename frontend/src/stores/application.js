import { defineStore } from "pinia";
import { ref } from "vue";
import api from "@/services/api";

export const useApplicationStore = defineStore("application", () => {
  // State
  const applications = ref([]);
  const currentApplication = ref(null);
  const loading = ref(false);
  const error = ref(null);

  // Actions
  const fetchApplications = async (params = {}) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.get("/api/applications/my-applications", {
        params,
      });
      applications.value = response.data.applications || [];
      return response.data;
    } catch (err) {
      error.value =
        err.response?.data?.message || "Failed to fetch applications";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const fetchCompanyApplications = async (params = {}) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.get("/api/applications/company-applications", {
        params,
      });
      applications.value = response.data.applications || [];
      return response.data;
    } catch (err) {
      error.value =
        err.response?.data?.message || "Failed to fetch applications";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const fetchApplication = async (id) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.get(`/api/applications/${id}`);
      currentApplication.value = response.data;
      return response.data;
    } catch (err) {
      error.value =
        err.response?.data?.message || "Failed to fetch application";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const createApplication = async (applicationData) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.post("/api/applications", applicationData);
      // The backend returns { message: '...', application: {...} }
      if (response.data.application) {
        applications.value.push(response.data.application);
      }
      return response.data;
    } catch (err) {
      error.value =
        err.response?.data?.message || "Failed to create application";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const updateApplication = async (id, applicationData) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.put(
        `/api/applications/${id}`,
        applicationData,
      );
      const index = applications.value.findIndex((a) => a.id === id);
      if (index !== -1) {
        applications.value[index] = response.data;
      }
      currentApplication.value = response.data;
      return response.data;
    } catch (err) {
      error.value =
        err.response?.data?.message || "Failed to update application";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const deleteApplication = async (id) => {
    try {
      loading.value = true;
      error.value = null;
      await api.delete(`/api/applications/${id}`);
      applications.value = applications.value.filter((a) => a.id !== id);
    } catch (err) {
      error.value =
        err.response?.data?.message || "Failed to delete application";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const updateApplicationStatus = async (id, status, notes = "") => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.put(`/api/applications/${id}/status`, {
        status,
        company_notes: notes,
      });
      // Update the application in the list
      const index = applications.value.findIndex((a) => a.id === id);
      if (index !== -1) {
        applications.value[index] = response.data.application;
      }
      return response.data;
    } catch (err) {
      error.value =
        err.response?.data?.message || "Failed to update application status";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  return {
    applications,
    currentApplication,
    loading,
    error,
    fetchApplications,
    fetchCompanyApplications,
    fetchApplication,
    createApplication,
    updateApplication,
    updateApplicationStatus,
    deleteApplication,
  };
});
