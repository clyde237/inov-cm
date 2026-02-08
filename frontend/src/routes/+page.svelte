<script lang="ts">
  // L'URL de ton API Python
  const API_URL = 'http://localhost:8000';

  let email: string = '';
  let password: string = '';
  let isLoading = false;
  let errorMessage: string = '';

  async function handleLogin() {
    isLoading = true;
    errorMessage = '';

    try {
      const response = await fetch(`${API_URL}/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email: email,
          password: password
        })
      });

      const data = await response.json();

      if (response.ok) {
        // Succès : On sauvegarde le token et on redirige
        // Pour l'instant on le met dans localStorage, plus tard on utilisera les cookies SvelteKit
        localStorage.setItem('access_token', data.access_token);
        
        // Redirection vers le dashboard
        window.location.href = '/app/dashboard';
      } else {
        // Erreur (Mauvais mot de passe)
        errorMessage = data.detail || "Erreur de connexion";
      }
    } catch (error) {
      console.error(error);
      errorMessage = "Impossible de contacter le serveur.";
    } finally {
      isLoading = false;
    }
  }
</script>

<div class="flex items-center justify-center min-h-screen bg-gray-100 px-4">
  <div class="bg-white p-8 rounded-xl shadow-xl w-full max-w-md">
    
    <!-- Logo Zone (inchangée) -->
    <div class="flex justify-center mb-6">
      <div class="h-24 w-24 rounded-full bg-orange-100 flex items-center justify-center border-4 border-white shadow-sm -mt-16">
        <span class="text-4xl">🚀</span> 
      </div>
    </div>

    <div class="text-center mb-8">
      <h1 class="text-3xl font-extrabold text-gray-800 tracking-tight">Welcome Back</h1>
      <p class="text-gray-500 mt-2 text-sm">Connectez-vous pour accéder à votre espace</p>
    </div>

    <!-- Message d'erreur -->
    {#if errorMessage}
      <div class="mb-4 p-3 bg-red-50 text-red-600 text-sm rounded-lg border border-red-200 text-center">
        {errorMessage}
      </div>
    {/if}

    <form on:submit|preventDefault={handleLogin}>
      <div class="mb-5">
        <label for="email" class="block text-gray-700 text-sm font-semibold mb-2">Adresse Email</label>
        <input 
          type="email" 
          id="email" 
          bind:value={email} 
          placeholder="admin@inov.cm"
          class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-orange-500 transition duration-200"
          required 
        />
      </div>

      <div class="mb-6">
        <label for="password" class="block text-gray-700 text-sm font-semibold mb-2">Mot de passe</label>
        <input 
          type="password" 
          id="password" 
          bind:value={password} 
          placeholder="admin123"
          class="w-full px-4 py-3 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-orange-500 transition duration-200"
          required 
        />
      </div>

      <button 
        type="submit" 
        disabled={isLoading}
        class="w-full bg-orange-500 hover:bg-orange-600 text-white font-bold py-3 px-4 rounded-lg shadow-md hover:shadow-lg transform hover:-translate-y-0.5 transition duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {#if isLoading}
          Connexion...
        {:else}
          Se connecter
        {/if}
      </button>
    </form>

    <div class="mt-8 text-center border-t border-gray-100 pt-6">
      <p class="text-gray-600 text-sm">
        Test: admin@inov.cm / admin123
      </p>
    </div>

  </div>
</div>