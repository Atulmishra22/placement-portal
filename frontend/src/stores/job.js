import { defineStore } from "pinia";
import { ref } from "vue";
import api from "@/services/api";

export const useJobStore = defineStore("job", () => {
  // State
  const jobs = ref([]);
  const currentJob = ref(null);
  const loading = ref(false);
  const error = ref(null);

  // Actions
  const fetchJobs = async (params = {}) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.get("/api/jobs", { params });
      jobs.value = response.data.jobs || [];
      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Failed to fetch jobs";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const fetchJob = async (id) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.get(`/api/jobs/${id}`);
      currentJob.value = response.data;
      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Failed to fetch job";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const createJob = async (jobData) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.post("/api/jobs", jobData);
      if (response.data.job) {
        jobs.value.push(response.data.job);
      }
      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Failed to create job";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const updateJob = async (id, jobData) => {
    try {
      loading.value = true;
      error.value = null;
      const response = await api.put(`/api/jobs/${id}`, jobData);
      const index = jobs.value.findIndex((j) => j.id === id);
      if (index !== -1) {
        jobs.value[index] = response.data;
      }
      currentJob.value = response.data;
      return response.data;
    } catch (err) {
      error.value = err.response?.data?.message || "Failed to update job";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  const deleteJob = async (id) => {
    try {
      loading.value = true;
      error.value = null;
      await api.delete(`/api/jobs/${id}`);
      jobs.value = jobs.value.filter((j) => j.id !== id);
    } catch (err) {
      error.value = err.response?.data?.message || "Failed to delete job";
      throw err;
    } finally {
      loading.value = false;
    }
  };

  return {
    jobs,
    currentJob,
    loading,
    error,
    fetchJobs,
    fetchJob,
    createJob,
    updateJob,
    deleteJob,
  };
});
