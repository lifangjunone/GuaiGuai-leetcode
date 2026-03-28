import { defineStore } from "pinia";
import { ref, computed } from "vue";
import axios from "axios";

const API = "/api";

export const useProblemStore = defineStore("problems", () => {
  const dailyProblems = ref([]);
  const currentProblem = ref(null);
  const leetcodeDetail = ref(null);
  const loading = ref(false);
  const error = ref("");
  const loginStatus = ref({ isLoggedIn: false, username: "" });
  const completedProblems = ref(JSON.parse(localStorage.getItem("completed") || "[]"));
  const dailyProblemCount = ref(Number(localStorage.getItem("daily_problem_count") || "3"));

  function normalizeDailyProblemCount(value) {
    const parsed = Number(value);
    if (!Number.isFinite(parsed)) {
      return 3;
    }

    return Math.min(20, Math.max(1, Math.floor(parsed)));
  }

  function setDailyProblemCount(value) {
    const normalized = normalizeDailyProblemCount(value);
    dailyProblemCount.value = normalized;
    localStorage.setItem("daily_problem_count", String(normalized));
    return normalized;
  }

  dailyProblemCount.value = normalizeDailyProblemCount(dailyProblemCount.value);

  const completedToday = computed(
    () => dailyProblems.value.filter(p => completedProblems.value.includes(p.id)).length
  );

  async function fetchDailyProblems() {
    loading.value = true;
    error.value = "";
    try {
      const count = normalizeDailyProblemCount(dailyProblemCount.value);
      const { data } = await axios.get(`${API}/problems/daily`, {
        params: { count },
      });
      dailyProblems.value = data.problems;
    } catch (e) {
      error.value = "获取题目失败，请确认后端服务已启动";
    } finally {
      loading.value = false;
    }
  }

  async function fetchProblem(slug) {
    loading.value = true;
    error.value = "";
    try {
      const { data } = await axios.get(`${API}/problems/slug/${slug}`);
      currentProblem.value = data;
    } catch (e) {
      error.value = "题目不存在";
    } finally {
      loading.value = false;
    }
  }

  async function fetchLeetcodeDetail(slug) {
    try {
      const { data } = await axios.get(`${API}/problems/${slug}/leetcode`);
      leetcodeDetail.value = data?.data?.question || null;
    } catch (e) {
      leetcodeDetail.value = null;
    }
  }

  async function submitCode(slug, code, lang, questionId) {
    const { data } = await axios.post(`${API}/submit/`, {
      slug,
      code,
      lang,
      question_id: String(questionId),
    });
    return data;
  }

  async function pollResult(submissionId) {
    const { data } = await axios.get(`${API}/submit/poll/${submissionId}`);
    return data;
  }

  async function login(session, csrfToken) {
    const { data } = await axios.post(`${API}/auth/login`, {
      session,
      csrf_token: csrfToken,
    });
    loginStatus.value = data;
    localStorage.setItem("session", session);
    localStorage.setItem("csrf_token", csrfToken);
    return data;
  }

  async function verifyLogin() {
    try {
      // Auto-restore saved credentials
      const session = localStorage.getItem("session") || "";
      const csrf = localStorage.getItem("csrf_token") || "";
      if (session && csrf) {
        await axios.post(`${API}/auth/login`, { session, csrf_token: csrf });
      }
      const { data } = await axios.get(`${API}/auth/verify`);
      loginStatus.value = data;
    } catch (e) {
      loginStatus.value = { isLoggedIn: false, username: "" };
    }
  }

  function markCompleted(id) {
    if (!completedProblems.value.includes(id)) {
      completedProblems.value.push(id);
      localStorage.setItem("completed", JSON.stringify(completedProblems.value));
    }
  }

  return {
    dailyProblems,
    currentProblem,
    leetcodeDetail,
    loading,
    error,
    loginStatus,
    completedProblems,
    dailyProblemCount,
    completedToday,
    normalizeDailyProblemCount,
    setDailyProblemCount,
    fetchDailyProblems,
    fetchProblem,
    fetchLeetcodeDetail,
    submitCode,
    pollResult,
    login,
    verifyLogin,
    markCompleted,
  };
});
