import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(err);
  }
);

export const auth = {
  sendCode: (phone: string) => api.post('/auth/send-code/', { phone }),
  verifyCode: (phone: string, code: string) => api.post('/auth/verify-code/', { phone, code }),
  register: (data: any) => api.post('/auth/register/', data),
  me: () => api.get('/auth/me/'),
};

export const vacancies = {
  list: (params?: any) => api.get('/vacancies/', { params }),
  detail: (id: number) => api.get(`/vacancies/${id}/`),
  create: (data: any) => api.post('/vacancies/', data),
};

export const applications = {
  list: (params?: any) => api.get('/applications/', { params }),
  create: (data: any) => api.post('/applications/', data),
};

export default api;
