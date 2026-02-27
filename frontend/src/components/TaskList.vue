<!--
TaskList.vue
Fully Professional CRUD + Validation + File Upload
-->

<script setup>
import { ref, onMounted, watch, computed } from "vue"
import debounce from "lodash/debounce"
import api from "@/services/api"
// import { t } from "vue-router/dist/index-DFCq6eJK"

const tasks = ref([])
const search = ref("")
const loading = ref(false)
const showModal = ref(false)
const isEditing = ref(false)
const toast = ref(null)
const errors = ref({})

const form = ref({
  id: null,
  name: "",
  title: "",
  description: "",
  status: "pending",
  due_date: "",
  resume: null,
  phone_number: ""
})

/* ---------------- FETCH ---------------- */

const fetchTasks = async () => {
  try {
    loading.value = true
    const response = await api.get(`tasks/?search=${search.value}`)
    tasks.value = response.data
  } finally {
    loading.value = false
  }
}

const debouncedFetch = debounce(fetchTasks, 500)
watch(search, () => debouncedFetch())
onMounted(fetchTasks)

/* ---------------- TOAST ---------------- */

const showToast = (message, type = "success") => {
  toast.value = { message, type }
  setTimeout(() => (toast.value = null), 3000)
}

/* ---------------- VALIDATION ---------------- */

const validateForm = () => {
  errors.value = {}

  if (!form.value.name.trim())
    errors.value.name = "Candidate name is required"

  if (!form.value.title.trim())
    errors.value.title = "Title is required"

  if (!form.value.description.trim())
    errors.value.description = "Description is required"

  if (!form.value.due_date)
    errors.value.due_date = "Schedule date is required"

  if (form.value.phone_number) {
    const phoneRegex = /^\+?[0-9]{10,15}$/
    if (!phoneRegex.test(form.value.phone_number)) {
      errors.value.phone_number =
        "Phone number must be 10-15 digits, optionally starting with +"
    }
  }

  return Object.keys(errors.value).length === 0
}

const isFormValid = computed(() => {
  return (
    form.value.name &&
    form.value.title &&
    form.value.description &&
    form.value.due_date &&
    (!form.value.phone_number ||
      /^\+?[0-9]{10,15}$/.test(form.value.phone_number))
  )
})

/* ---------------- MODAL ---------------- */

const openCreateModal = () => {
  isEditing.value = false
  errors.value = {}
  form.value = {
    id: null,
    name: "",
    title: "",
    description: "",
    status: "pending",
    due_date: "",
    resume: null,
    phone_number: ""
  }
  showModal.value = true
}

const openEditModal = (task) => {
  isEditing.value = true
  errors.value = {}
  form.value = {
    id: task.id,
    name: task.name || "",
    title: task.title,
    description: task.description,
    status: task.status,
    due_date: task.due_date
      ? task.due_date.slice(0, 16)
      : "",
    resume: null,
    phone_number: task.phone_number || ""
  }
  showModal.value = true
}

/* ---------------- SAVE ---------------- */

const saveTask = async () => {

  if (!validateForm()) return

  try {
    const formData = new FormData()

    formData.append("name", form.value.name)
    formData.append("title", form.value.title)
    formData.append("description", form.value.description)
    formData.append("status", form.value.status)

    formData.append(
      "due_date",
      new Date(form.value.due_date).toISOString()
    )

    if (form.value.resume instanceof File) {
      formData.append("resume", form.value.resume)
    }
    formData.append("phone_number", form.value.phone_number)

    if (isEditing.value) {
      await api.patch(`tasks/${form.value.id}/`, formData)
      showToast("Interview updated successfully")
    } else {
      await api.post("tasks/", formData)
      showToast("Interview created successfully")
    }

    showModal.value = false
    fetchTasks()

  } catch (error) {
    showToast("Backend validation failed", "error")
    console.log(error.response?.data)
  }
}

/* ---------------- DELETE ---------------- */

const deletingId = ref(null)

const deleteTask = async (id) => {
  const confirmed = confirm("Are you sure you want to delete this interview?")

  if (!confirmed) return

  try {
    deletingId.value = id

    await api.delete(`tasks/${id}/`)

    showToast("Interview deleted successfully")

    fetchTasks()

  } catch (error) {
    showToast("Failed to delete interview", "error")
    console.log("Delete Error:", error.response?.data)
  } finally {
    deletingId.value = null
  }
}
</script>

<template>
  <div class="page">
    <div class="card">
      <div class="header">
        <h1>Interview Schedule</h1>
        <button class="btn-primary" @click="openCreateModal">
          + New Interview
        </button>
      </div>

      <div class="controls">
        <input v-model="search" placeholder="Search Interview..." />
      </div>

      <div v-if="loading" class="loader">Loading interviews...</div>

      <table v-if="tasks.length" class="task-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Title</th>
            <th>Description</th>
            <th>Status</th>
            <th>Schedule Date</th>
            <th>Resume</th>
            <th>Phone Number</th>
            <th style="text-align:right;">Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="task in tasks" :key="task.id">
            <td>{{ task.id }}</td>
            <td>{{ task.name }}</td>
            <td>{{ task.title }}</td>
            <td>{{ task.description }}</td>
            <td>
              <span
                :class="[
                  'badge',
                  task.status === 'completed'
                    ? 'badge-success'
                    : 'badge-pending'
                ]"
              >
                {{ task.status }}
              </span>
            </td>
            <td>{{ new Date(task.due_date).toLocaleString() }}</td>
            <td>
              <a v-if="task.resume_url"
                :href="task.resume_url"
                target="_blank">
                View Resume
              </a>
              <span v-else>-</span>
            </td>
            <td>{{ task.phone_number || "-" }}</td>
            <td class="actions">
              <button class="btn-edit" @click="openEditModal(task)">
                Edit
              </button>
              <button
                class="btn-delete"
                @click="deleteTask(task.id)"
                :disabled="deletingId === task.id"
              >
                <span v-if="deletingId === task.id">Deleting...</span>
                <span v-else>Delete</span>
              </button>
            </td>
          </tr>
        </tbody>
      </table>

      <div v-if="!loading && tasks.length === 0" class="empty">
        No interviews found.
      </div>
    </div>

    <!-- MODAL -->
    <div v-if="showModal" class="modal-overlay">
      <div class="modal">
        <h2>{{ isEditing ? "Edit Interview" : "Create Interview" }}</h2>

        <input
          v-model="form.name"
          placeholder="Candidate Name"
          :class="{ invalid: errors.name }"
        />
        <p v-if="errors.name" class="field-error">{{ errors.name }}</p>

        <input
          v-model="form.title"
          placeholder="Title"
          :class="{ invalid: errors.title }"
        />
        <p v-if="errors.title" class="field-error">{{ errors.title }}</p>

        <textarea
          v-model="form.description"
          placeholder="Description"
          :class="{ invalid: errors.description }"
        />
        <p v-if="errors.description" class="field-error">
          {{ errors.description }}
        </p>

        <select v-model="form.status">
          <option value="pending">Pending</option>
          <option value="completed">Completed</option>
        </select>

        <input
          type="datetime-local"
          v-model="form.due_date"
          :class="{ invalid: errors.due_date }"
        />
        <p v-if="errors.due_date" class="field-error">
          {{ errors.due_date }}
        </p>

        <input type="file" @change="e => form.resume = e.target.files[0]" />
        <input
          v-model="form.phone_number"
          placeholder="Phone Number (optional)"
          :class="{ invalid: errors.phone_number }"
        />
        <p v-if="errors.phone_number" class="field-error">
          {{ errors.phone_number }}
        </p>

        <div class="modal-actions">
          <button
            class="btn-primary"
            @click="saveTask"
            :disabled="!isFormValid"
          >
            Save
          </button>
          <button class="btn-secondary" @click="showModal = false">
            Cancel
          </button>
        </div>
      </div>
    </div>

    <!-- TOAST -->
    <div v-if="toast" :class="['toast', toast.type]">
      {{ toast.message }}
    </div>
  </div>
</template>

<style scoped>
.page { background: #f1f5f9; min-height: 100vh; padding: 40px; }
.card { background: white; padding: 30px; border-radius: 16px; box-shadow: 0 10px 30px rgba(0,0,0,0.05); }
.header { display: flex; justify-content: space-between; align-items: center; }
.controls { margin: 20px 0; }
input, textarea, select { width: 100%; padding: 10px; margin: 8px 0; border-radius: 8px; border: 1px solid #ddd; }
.invalid { border: 1px solid #ef4444 !important; }
.field-error { color: #ef4444; font-size: 12px; margin-top: -6px; margin-bottom: 6px; }
.task-table { width: 100%; border-collapse: collapse; }
.task-table th { background: #f8fafc; padding: 14px; text-align: left; }
.task-table td { padding: 14px; border-bottom: 1px solid #f1f5f9; }
.task-table tr:hover { background: #f9fafb; }
.actions { text-align: right; }
.badge { padding: 6px 12px; border-radius: 20px; font-size: 12px; }
.badge-success { background: #dcfce7; color: #166534; }
.badge-pending { background: #fef9c3; color: #854d0e; }
.btn-primary { background: #3b82f6; color: white; border: none; padding: 8px 14px; border-radius: 8px; cursor: pointer; }
.btn-primary:disabled { background: #94a3b8; cursor: not-allowed; }
.btn-secondary { background: #e2e8f0; border: none; padding: 8px 14px; border-radius: 8px; }
.btn-edit { background: #facc15; border: none; padding: 6px 10px; border-radius: 6px; margin-right: 6px; }
.btn-delete { background: #ef4444; color: white; border: none; padding: 6px 10px; border-radius: 6px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; justify-content: center; align-items: center; }
.modal { background: white; padding: 25px; border-radius: 12px; width: 400px; }
.toast { position: fixed; bottom: 30px; right: 30px; padding: 14px 20px; border-radius: 8px; color: white; }
.toast.success { background: #22c55e; }
.toast.error { background: #ef4444; }
.loader { text-align: center; margin: 20px 0; }
.empty { text-align: center; color: #94a3b8; margin-top: 20px; }
</style>