import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const api = {
  // Train model
  train: async (config) => {
    const response = await apiClient.post('/train', config);
    return response.data;
  },

  // Get topics
  getTopics: async () => {
    const response = await apiClient.get('/topics');
    return response.data;
  },

  // Predict topic
  predict: async (text) => {
    const response = await apiClient.post('/predict', { text });
    return response.data;
  },

  // Get documents
  getDocuments: async (limit = 50, offset = 0) => {
    const response = await apiClient.get(`/documents?limit=${limit}&offset=${offset}`);
    return response.data;
  },

  // Get t-SNE data
  getTsneData: async () => {
    const response = await apiClient.get('/documents/tsne');
    return response.data;
  },

  // List datasets
  getDatasets: async () => {
    const response = await apiClient.get('/datasets');
    return response.data;
  },

  // Upload custom dataset
  uploadDataset: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await apiClient.post('/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  }
};
