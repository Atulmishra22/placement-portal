import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '@/services/api'

export const useStudentStore = defineStore('student', () => {
  // State
  const students = ref([])
  const currentStudent = ref(null)
  const loading = ref(false)
  const error = ref(null)

  // Actions
  const fetchStudents = async (params = {}) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.get('/api/students', { params })
      students.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to fetch students'
      throw err
    } finally {
      loading.value = false
    }
  }

  const fetchStudent = async (id) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.get(`/api/students/${id}`)
      currentStudent.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to fetch student'
      throw err
    } finally {
      loading.value = false
    }
  }

  const createStudent = async (studentData) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.post('/api/students', studentData)
      students.value.push(response.data)
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to create student'
      throw err
    } finally {
      loading.value = false
    }
  }

  const updateStudent = async (id, studentData) => {
    try {
      loading.value = true
      error.value = null
      const response = await api.put(`/api/students/${id}`, studentData)
      const index = students.value.findIndex(s => s.id === id)
      if (index !== -1) {
        students.value[index] = response.data
      }
      currentStudent.value = response.data
      return response.data
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to update student'
      throw err
    } finally {
      loading.value = false
    }
  }

  const deleteStudent = async (id) => {
    try {
      loading.value = true
      error.value = null
      await api.delete(`/api/students/${id}`)
      students.value = students.value.filter(s => s.id !== id)
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to delete student'
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    students,
    currentStudent,
    loading,
    error,
    fetchStudents,
    fetchStudent,
    createStudent,
    updateStudent,
    deleteStudent
  }
})
