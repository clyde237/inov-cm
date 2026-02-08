<script lang="ts">
	import {
		LayoutDashboard,
		Calendar,
		Lightbulb,
		Settings,
		LogOut,
		Inbox,
		FileText,
		ChartLine,
		Zap
	} from '@lucide/svelte';

	// J'ai ajouté la propriété 'href' à chaque élément
	const menuItems = [
		{ name: 'Tableau de bord', icon: LayoutDashboard, active: true, href: '/app/dashboard' }, // Ajout de /app/
		{ name: 'Idées IA', icon: Lightbulb, active: false, href: '/app/idees-ia' }, // Ajout de /app/
		{ name: 'Calendrier', icon: Calendar, active: false, href: '/app/calendrier' }, // Ajout de /app/
		{ name: 'Contenus', icon: FileText, active: false, href: '/app/contenus' }, // Ajout de /app/
		{ name: 'Analyse', icon: ChartLine, active: false, href: '/app/analyse' }, // Ajout de /app/
		{ name: 'Commentaires', icon: Inbox, active: false, href: '/app/commentaires' } // Ajout de /app/
	];

	// --- AJOUT ICI : Fonction de Déconnexion ---
  function handleLogout() {
    // 1. Supprimer le token du stockage du navigateur
    localStorage.removeItem('access_token');
    
    // 2. Rediriger l'utilisateur vers la page de connexion
    window.location.href = '/';
  }
</script>

<aside
	class="flex h-screen w-64 flex-col justify-between border-r border-gray-200 bg-white shadow-sm"
>
	<!-- Zone 1: Logo -->
	<div class="flex items-center justify-center border-b border-gray-100 p-6">
		<div class="flex items-center gap-2 text-2xl font-bold text-orange-500">
			<span class="rounded-lg bg-orange-500 p-2 text-white">
				<Zap class="h-6 w-6" />
			</span>
			<span>Inov CMS</span>
			<!-- J'ai mis Inov CMS pour le contexte -->
		</div>
	</div>

	<!-- Zone 2: Navigation -->
	<nav class="flex-1 space-y-2 overflow-y-auto px-4 py-6">
		{#each menuItems as item}
			<!-- On utilise le href dynamique ici -->
			<a
				href={item.href}
				class="flex items-center gap-3 rounded-lg px-4 py-3 transition-colors duration-200
        {item.active
					? 'bg-orange-50 font-semibold text-orange-600'
					: 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'}"
			>
				<svelte:component this={item.icon} class="h-5 w-5" />
				<span>{item.name}</span>
			</a>
		{/each}
	</nav>

	<!-- Zone 3: Config et Déconnexion -->
	<div class="space-y-2 border-t border-gray-100 p-4">
		<a
			href="/app/parametres"
			class="flex w-full items-center gap-3 rounded-lg px-4 py-3 text-gray-600 transition-colors hover:bg-gray-50"
		>
			<Settings class="h-5 w-5" />
			<span>Paramètres</span>
		</a>
		<button
			on:click={handleLogout}
			class="flex w-full items-center gap-3 rounded-lg px-4 py-3 font-medium text-red-500 transition-colors hover:bg-red-50"
		>
			<LogOut class="h-5 w-5" />
			<span>Déconnexion</span>
		</button>
	</div>
</aside>
