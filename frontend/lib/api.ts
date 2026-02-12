// API base URL - update to port 8003
export const API_URL = "http://127.0.0.1:8003";

/**
 * API fetch wrapper with JWT token handling
 */
export async function apiFetch(
  endpoint: string,
  options: RequestInit = {}
) {
  const token = typeof window !== 'undefined' 
    ? localStorage.getItem("token") 
    : null;

  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      Authorization: token ? `Bearer ${token}` : "",
      ...(options.headers || {}),
    },
  });

  return response;
}

/**
 * API helper functions
 */
export const api = {
  // Auth
  login: async (email: string, password: string) => {
    const response = await apiFetch("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });
    return response.json();
  },

  register: async (email: string, password: string) => {
    const response = await apiFetch("/auth/register", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });
    return response.json();
  },

  getCurrentUser: async () => {
    const response = await apiFetch("/auth/me");
    if (!response.ok) throw new Error("Not authenticated");
    return response.json();
  },

  // Products
  getProducts: async () => {
    const response = await apiFetch("/products");
    return response.json();
  },

  getProduct: async (id: number) => {
    const response = await apiFetch(`/products/${id}`);
    return response.json();
  },

  createProduct: async (product: any) => {
    const response = await apiFetch("/products", {
      method: "POST",
      body: JSON.stringify(product),
    });
    return response.json();
  },

  // Cart
  getCart: async () => {
    const response = await apiFetch("/cart");
    if (!response.ok) throw new Error("Failed to get cart");
    return response.json();
  },

  addToCart: async (product_id: number, quantity: number) => {
    const response = await apiFetch(
      `/cart/add?product_id=${product_id}&quantity=${quantity}`,
      { method: "POST" }
    );
    return response.json();
  },

  clearCart: async () => {
    const response = await apiFetch("/cart/clear", {
      method: "DELETE",
    });
    return response.json();
  },

  // Orders
  checkout: async () => {
    const response = await apiFetch("/orders/checkout", {
      method: "POST",
    });
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || "Checkout failed");
    }
    return response.json();
  },

  getOrders: async () => {
    const response = await apiFetch("/orders");
    return response.json();
  },

  getOrder: async (id: number) => {
    const response = await apiFetch(`/orders/${id}`);
    return response.json();
  },
};
