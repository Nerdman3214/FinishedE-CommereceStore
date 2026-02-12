'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'

export default function Home() {
  const [userType, setUserType] = useState<'admin' | 'customer' | null>(null)
  const router = useRouter()

  const handleSelection = (type: 'admin' | 'customer') => {
    setUserType(type)
    if (type === 'admin') {
      router.push('/admin')
    } else {
      router.push('/auth/login')
    }
  }

  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="z-10 max-w-5xl w-full items-center justify-center font-mono text-sm">
        <h1 className="text-4xl font-bold text-center mb-8">
          Welcome to E-Commerce Store
        </h1>
        
        <div className="flex gap-6 justify-center mt-12">
          <button
            onClick={() => handleSelection('admin')}
            className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-6 px-12 rounded-lg text-xl transition-all shadow-lg"
          >
            Admin Portal
          </button>
          
          <button
            onClick={() => handleSelection('customer')}
            className="bg-green-600 hover:bg-green-700 text-white font-bold py-6 px-12 rounded-lg text-xl transition-all shadow-lg"
          >
            Customer Portal
          </button>
        </div>

        {userType && (
          <div className="mt-8 p-4 bg-white rounded-lg shadow text-center">
            <p className="text-lg">
              You selected: <span className="font-bold text-blue-600">{userType}</span>
            </p>
          </div>
        )}
      </div>
    </main>
  )
}
