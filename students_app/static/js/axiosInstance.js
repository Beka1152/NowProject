import axios from "https://cdn.jsdelivr.net/npm/axios@1.7.1/dist/axios.min.js";

const axiosInstance = axios.create({
  baseURL: "http://127.0.0.1:8000", // твой локальный сервер Django
  headers: {
    "X-Requested-With": "XMLHttpRequest",
  },
});

export default axiosInstance;
