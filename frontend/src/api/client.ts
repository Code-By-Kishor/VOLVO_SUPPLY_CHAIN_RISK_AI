import axios from 'axios';
export const api = axios.create({ baseURL: (window as any).__API_BASE__ || 'http://127.0.0.1:8000/api' });
