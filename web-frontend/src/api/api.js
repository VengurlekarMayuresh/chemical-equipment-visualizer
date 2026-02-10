import axios from "axios";
import { supabase } from "../supabaseClient";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/api/",
  headers: {
    "Content-Type": "application/json",
  },
});

// attach token automatically
API.interceptors.request.use(async (req) => {
  const { data: { session } } = await supabase.auth.getSession();

  if (session?.access_token) {
    req.headers.Authorization = `Bearer ${session.access_token}`;
  }

  // Don't override Content-Type for FormData
  if (req.data instanceof FormData) {
    delete req.headers["Content-Type"];
  }
  return req;
});

export default API;