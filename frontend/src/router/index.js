/*
Defines application routes.
Maps "/" to TaskList component.
*/

import { createRouter, createWebHistory } from "vue-router"
import { useAuthStore } from "@/store/auth"
import TaskList from "../components/TaskList.vue"
import LoginView from "../views/LoginView.vue"

const routes = [
  { path: "/login", component: LoginView },
  { path: "/", component: TaskList, meta: { requiresAuth: true } }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const auth = useAuthStore()

  if (to.meta.requiresAuth && !auth.access) {
    next("/login")
  } else {
    next()
  }
})

export default router