/*
Auth Store
Handles login, logout and token management.
*/

import { defineStore } from "pinia"
import api from "@/services/api"

export const useAuthStore = defineStore("auth", {
  state: () => ({
    access: localStorage.getItem("access") || null,
  }),

  actions: {
    async login(username, password) {
      const response = await api.post("token/", {
        username,
        password
      })

      this.access = response.data.access
      localStorage.setItem("access", this.access)
    },

    logout() {
      this.access = null
      localStorage.removeItem("access")
    }
  }
})