import axios from 'axios';

const BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

export const api = axios.create({
  baseURL: BASE_URL,
  headers: { 'Content-Type': 'application/json' },
});

export const searchDrugs = (query: string) =>
  api.get(`/drugs/search?q=${encodeURIComponent(query)}`);

export const getAllDrugs = () =>
  api.get('/drugs/all');

export const checkInteractions = (drugs: string[]) =>
  api.post('/interactions/check', { drugs });

export const getDrugInfo = (name: string) =>
  api.get(`/drug/info?name=${encodeURIComponent(name)}`);

export const parsePrescription = (text: string) =>
  api.post('/nlp/parse', { text });

export const getGraphData = (drugs: string[]) =>
  api.post('/graph/data', { drugs });

export const getSideEffects = (drugs: string[]) =>
  api.post('/side-effects', { drugs });
