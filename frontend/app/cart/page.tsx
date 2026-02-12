'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { api } from 'lib/api';
import { isAuthenticated } from 'lib/auth';
import type { Cart, Product } from 'types';

export default function CartPage() {
  const [cart, setCart] = useState<Cart | null>(null);
  const [products, setProducts] = useState<Map<number, Product>>(new Map());
  const [loading, setLoading] = useState(true);
  const [checkingOut, setCheckingOut] = useState(false);
  const [message, setMessage] = useState('');
  const router = useRouter();

  useEffect(() => {
    if (!isAuthenticated()) {
      router.push('/auth/login');
      return;
    }

    fetchCart();
    fetchProducts();
  }, [router]);

  const fetchCart = async () => {
    try {
      const data = await api.getCart();
      setCart(data);
    } catch (error) {
      console.error('Failed to fetch cart:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchProducts = async () => {
    try {
      const data = await api.getProducts();
      const productMap = new Map(data.map((p: Product) => [p.id, p]));
      setProducts(productMap);
    } catch (error) {
      console.error('Failed to fetch products:', error);
    }
  };

  const handleCheckout = async () => {
    setCheckingOut(true);
    setMessage('');

    try {
      const order = await api.checkout();
      setMessage(`✅ Order placed successfully! Order #${order.id}`);
      setTimeout(() => {
        router.push('/orders');
      }, 2000);
    } catch (error: any) {
      setMessage(`❌ Checkout failed: ${error.message}`);
    } finally {
      setCheckingOut(false);
    }
  };

  const calculateTotal = () => {
    if (!cart || !cart.items) return 0;
    return cart.items.reduce((total, item) => {
      const product = products.get(item.product_id);
      return total + (product ? product.price * item.quantity : 0);
    }, 0);
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading cart...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="container mx-auto px-4 py-8">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-4xl font-bold">Shopping Cart</h1>
          <Link
            href="/products"
            className="text-blue-600 hover:text-blue-800 underline"
          >
            ← Continue Shopping
          </Link>
        </div>

        {message && (
          <div className={`mb-4 p-4 rounded ${
            message.includes('✅') ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
          }`}>
            {message}
          </div>
        )}

        {!cart || !cart.items || cart.items.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-xl text-gray-600 mb-4">Your cart is empty</p>
            <Link
              href="/products"
              className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-2 rounded"
            >
              Browse Products
            </Link>
          </div>
        ) : (
          <div className="bg-white rounded-lg shadow p-6">
            <div className="space-y-4 mb-6">
              {cart.items.map((item) => {
                const product = products.get(item.product_id);
                return (
                  <div
                    key={item.id}
                    className="flex justify-between items-center border-b pb-4"
                  >
                    <div>
                      <h3 className="font-semibold text-lg">
                        {product?.name || `Product #${item.product_id}`}
                      </h3>
                      <p className="text-gray-600">Quantity: {item.quantity}</p>
                    </div>
                    <div className="text-right">
                      <p className="font-semibold text-lg">
                        ${product ? (product.price * item.quantity).toFixed(2) : '0.00'}
                      </p>
                      <p className="text-sm text-gray-600">
                        ${product?.price.toFixed(2)} each
                      </p>
                    </div>
                  </div>
                );
              })}
            </div>

            <div className="border-t pt-4">
              <div className="flex justify-between items-center text-2xl font-bold mb-6">
                <span>Total:</span>
                <span className="text-green-600">
                  ${calculateTotal().toFixed(2)}
                </span>
              </div>

              <button
                onClick={handleCheckout}
                disabled={checkingOut}
                className="w-full bg-green-600 hover:bg-green-700 text-white font-bold py-3 rounded disabled:opacity-50"
              >
                {checkingOut ? 'Processing...' : 'Checkout'}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
