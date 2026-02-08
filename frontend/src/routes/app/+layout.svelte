<script lang="ts">
  import { onMount } from 'svelte';
  import { goto } from '$app/navigation'; // Pour la redirection
  import Sidebar from '$lib/components/Sidebar.svelte';
  import Topbar from '$lib/components/Topbar.svelte';

  // Variable pour savoir si l'utilisateur est autorisé à voir la page
  let isAuthenticated = false;

  onMount(() => {
    // Cette fonction ne s'exécute que dans le navigateur (pas sur le serveur)
    // C'est sécurisé pour accéder à localStorage ici
    const token = localStorage.getItem('access_token');

    if (!token) {
      // Si pas de token -> Redirection immédiate vers la login
      goto('/');
    } else {
      // Si token -> On autorise l'affichage
      isAuthenticated = true;
    }
  });
</script>

<!-- Si ce n'est pas encore authentifié (durant la vérification), on affiche un écran de chargement ou rien -->
{#if !isAuthenticated}
  <div class="flex h-screen items-center justify-center bg-gray-100">
    <div class="text-center">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-orange-500 mx-auto mb-4"></div>
      <p class="text-gray-500">Vérification de la sécurité...</p>
    </div>
  </div>

<!-- Si authentifié, on affiche le layout normal (Sidebar + Contenu) -->
{:else}
  <div class="flex h-screen bg-gray-50 overflow-hidden">
    <Sidebar />
    <div class="flex-1 flex flex-col min-w-0 overflow-hidden">
      <Topbar title="Socialhub" />
      <main class="flex-1 overflow-y-auto p-4 md:p-8">
        <slot />
      </main>
    </div>
  </div>
{/if}