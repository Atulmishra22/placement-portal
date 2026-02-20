import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '@/services/api'

export const useCompanyStore = defineStore('company', () => {
  // State
  const companies = ref([])
  const currentCompany = ref(null)
  const loading = ref(false)
  const error = ref(null)

  // Actions
  const fetchCompanies = async (params = {}) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.get('/api/companies', { params })
      companies.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to fetch companies'
      throw err
    } finally {
      loading.value = false
    }
  }

  const fetchCompany = async (id) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.get(`/api/companies/${id}`)
      currentCompany.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to fetch company'
      throw err
    } finally {
      loading.value = false
    }
  }

  const createCompany = async (companyData) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.post('/api/companies', companyData)
      companies.value.push(response.data)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to create company'
      throw err
    } finally {
      loading.value = false
    }
  }

  const updateCompany = async (id, companyData) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.put(`/api/companies/${id}`, companyData)
      const index = companies.value.findIndex(c => c.id === id)
      if (index !== -1) {
        companies.value[index] = response.data
      }
      currentCompany.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to update company'
      throw err
    } finally {
      loading.value = false
    }
  }

  const deleteCompany = async (id) => {
    try {
      loading.value = true
      error.value = null
      await api.delete(`/api/companies/${id}`)
      companies.value = companies.value.filter(c => c.id !== id)
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to delete company'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    companies,
    currentCompany,
    loading,
    error,
    fetchCompanies,
    fetchCompany,
    createCompany,
    updateCompany,
    deleteCompany
  }
})
