<script setup>
import { useAuthStore } from "@/store/auth"
import { useRouter } from "vue-router"

const auth = useAuthStore()
const router = useRouter()

const logout = () => {
  auth.logout()
  router.push("/login")
}
</script>

<template>
  <div>
    <nav v-if="auth.access" class="navbar">
      <div class="logo">Interview Schedule Data</div>
      <button @click="logout">Logout</button>
    </nav>

    <router-view />
  </div>
</template>

<style>
.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 30px;
  background: #1e293b;
  color: white;
}

.logo {
  font-weight: bold;
  font-size: 18px;
}

.navbar button {
  background: #ef4444;
  border: none;
  padding: 6px 12px;
  color: white;
  border-radius: 6px;
  cursor: pointer;
}
</style>