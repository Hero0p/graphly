import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
    baseURL: API_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export const checkHealth = async () => {
    try {
        const response = await api.get('/health');
        return response.data;
    } catch (error) {
        console.error('Health check failed:', error);
        throw error;
    }
};

export const processUrl = async (url: string) => {
    try {
        const response = await api.post('/process/url', { url });
        return response.data;
    } catch (error) {
        console.error('Process URL failed:', error);
        throw error;
    }
};

export const processText = async (text: string) => {
    try {
        const response = await api.post('/process/text', { text });
        return response.data;
    } catch (error) {
        console.error('Process Text failed:', error);
        throw error;
    }
};

export default api;
