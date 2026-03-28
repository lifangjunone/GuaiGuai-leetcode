import { createRouter, createWebHistory } from "vue-router";
import HomeView from "../views/HomeView.vue";
import ProblemView from "../views/ProblemView.vue";
import SettingsView from "../views/SettingsView.vue";

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", name: "home", component: HomeView },
    { path: "/problem/:slug", name: "problem", component: ProblemView },
    { path: "/settings", name: "settings", component: SettingsView },
  ],
});

export default router;
