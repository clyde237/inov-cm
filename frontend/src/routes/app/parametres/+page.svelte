<script lang="ts">
  import { onMount } from 'svelte';
	import {
		Users,
		Key,
		Shield,
		Settings,
		ToggleLeft,
		ToggleRight,
		Plus,
		Trash2,
		Edit,
		Check,
		X
	} from '@lucide/svelte';

	// --- Navigation des onglets ---
	let activeTab = 'users'; // 'users' ou 'integrations'

	// --- Données Utilisateurs ---
	interface User {
		id: number;
		name: string;
		email: string;
		role: 'Admin' | 'Éditeur' | 'Lecteur';
		status: 'Actif' | 'Inactif';
	}

	const users: User[] = [
		{ id: 1, name: 'Jean Dupont', email: 'jean@inov.cm', role: 'Admin', status: 'Actif' },
		{ id: 2, name: 'Marc Doe', email: 'marc@inov.cm', role: 'Éditeur', status: 'Actif' },
		{ id: 3, name: 'Sarah Koné', email: 'sarah@inov.cm', role: 'Lecteur', status: 'Inactif' }
	];

	function getRoleBadge(role: string) {
		switch (role) {
			case 'Admin':
				return 'bg-purple-100 text-purple-700';
			case 'Éditeur':
				return 'bg-blue-100 text-blue-700';
			default:
				return 'bg-gray-100 text-gray-700';
		}
	}

	// --- Données Intégrations ---
	let openRouterKey = '';
	let getLateKey = '';

	// État des plateformes (Activé/Désactivé)
	let platforms = [
		{ name: 'Facebook', key: 'facebook', active: true },
		{ name: 'LinkedIn', key: 'linkedin', active: true },
		{ name: 'Twitter / X', key: 'twitter', active: false },
		{ name: 'Instagram', key: 'instagram', active: true },
		{ name: 'TikTok', key: 'tiktok', active: false }
	];

	function togglePlatform(index: number) {
		platforms[index].active = !platforms[index].active;
	}

onMount(() => {
  // Au chargement, on demande à Python les clés actuelles
  fetch('http://localhost:8000/get-settings') // Il faudra créer cette route GET aussi
    .then(res => res.json())
    .then(data => {
      if(data) {
        openRouterKey = data.openrouter_key || '';
        getLateKey = data.getlate_key || '';
      }
    });
});

async function saveIntegrations() {
  try {
    const response = await fetch("http://localhost:8000/save-settings", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        openrouter_key: openRouterKey,
        getlate_key: getLateKey
      })
    });

    if (response.ok) {
      alert('Configuration sauvegardée dans la base de données !');
    } else {
      alert('Erreur lors de la sauvegarde.');
    }
  } catch (error) {
    console.error(error);
    alert('Impossible de contacter le serveur.');
  }
}
</script>

<div class="flex h-full flex-col gap-6 md:flex-row">
	<!-- Colonne Gauche : Navigation Paramètres -->
	<div class="w-full flex-shrink-0 md:w-64">
		<div class="overflow-hidden rounded-xl border border-gray-200 bg-white shadow-sm">
			<div class="border-b border-gray-100 p-4">
				<h2 class="text-sm font-bold tracking-wider text-gray-500 uppercase">Paramètres</h2>
			</div>
			<nav class="space-y-1 p-2">
				<button
					on:click={() => (activeTab = 'users')}
					class="flex w-full items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium transition-colors {activeTab ===
					'users'
						? 'bg-orange-50 text-orange-700'
						: 'text-gray-600 hover:bg-gray-50'}"
				>
					<Users class="h-4 w-4" />
					Utilisateurs & Rôles
				</button>
				<button
					on:click={() => (activeTab = 'integrations')}
					class="flex w-full items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium transition-colors {activeTab ===
					'integrations'
						? 'bg-orange-50 text-orange-700'
						: 'text-gray-600 hover:bg-gray-50'}"
				>
					<Key class="h-4 w-4" />
					API & Plateformes
				</button>
				<button
					class="flex w-full cursor-not-allowed items-center gap-3 rounded-lg px-4 py-3 text-sm font-medium text-gray-400"
					title="Bientôt disponible"
				>
					<Settings class="h-4 w-4" />
					Général
				</button>
			</nav>
		</div>
	</div>

	<!-- Colonne Droite : Contenu -->
	<div class="flex-1">
		<!-- ONGLET 1: UTILISATEURS -->
		{#if activeTab === 'users'}
			<div class="rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
				<div class="mb-6 flex items-center justify-between">
					<div>
						<h2 class="text-xl font-bold text-gray-800">Gestion des Utilisateurs</h2>
						<p class="text-sm text-gray-500">
							Ajoutez des membres et définissez leurs droits d'accès.
						</p>
					</div>
					<button
						class="flex items-center gap-2 rounded-lg bg-orange-500 px-4 py-2 text-sm font-medium text-white shadow-sm transition-colors hover:bg-orange-600"
					>
						<Plus class="h-4 w-4" />
						Nouvel Utilisateur
					</button>
				</div>

				<div class="overflow-x-auto">
					<table class="w-full text-left text-sm text-gray-600">
						<thead class="bg-gray-50 text-xs font-semibold text-gray-500 uppercase">
							<tr>
								<th class="rounded-l-lg px-6 py-4">Utilisateur</th>
								<th class="px-6 py-4">Rôle</th>
								<th class="px-6 py-4">Statut</th>
								<th class="rounded-r-lg px-6 py-4 text-right">Actions</th>
							</tr>
						</thead>
						<tbody class="divide-y divide-gray-100">
							{#each users as user}
								<tr class="hover:bg-gray-50">
									<td class="px-6 py-4">
										<div class="font-bold text-gray-800">{user.name}</div>
										<div class="text-xs text-gray-400">{user.email}</div>
									</td>
									<td class="px-6 py-4">
										<span
											class="rounded-full px-2.5 py-1 text-xs font-medium {getRoleBadge(user.role)}"
										>
											{user.role}
										</span>
									</td>
									<td class="px-6 py-4">
										<div class="flex items-center gap-2">
											<span
												class="h-2 w-2 rounded-full {user.status === 'Actif'
													? 'bg-green-500'
													: 'bg-gray-400'}"
											></span>
											{user.status}
										</div>
									</td>
									<td class="px-6 py-4 text-right">
										<div class="flex items-center justify-end gap-2">
											<button
												class="rounded-lg p-2 text-gray-400 transition-colors hover:bg-blue-50 hover:text-blue-600"
												title="Éditer"
											>
												<Edit class="h-4 w-4" />
											</button>
											<button
												class="rounded-lg p-2 text-gray-400 transition-colors hover:bg-red-50 hover:text-red-600"
												title="Supprimer"
											>
												<Trash2 class="h-4 w-4" />
											</button>
										</div>
									</td>
								</tr>
							{/each}
						</tbody>
					</table>
				</div>
			</div>
		{/if}

		<!-- ONGLET 2: INTEGRATIONS -->
		{#if activeTab === 'integrations'}
			<div class="space-y-6">
				<!-- Section 1: Clés API -->
				<div class="rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
					<h2 class="mb-4 flex items-center gap-2 text-xl font-bold text-gray-800">
						<Shield class="h-5 w-5 text-orange-500" />
						Clés API
					</h2>
					<p class="mb-6 text-sm text-gray-500">
						Configurez les accès tiers pour l'IA et la gestion multi-plateforme.
					</p>

					<div class="grid grid-cols-1 gap-6 md:grid-cols-2">
						<!-- OpenRouter -->
						<div class="rounded-lg border border-gray-200 bg-gray-50/50 p-4">
							<label class="mb-2 block text-sm font-semibold text-gray-700"
								>Clé API OpenRouter (IA)</label
							>
							<div class="flex gap-2">
								<input
									type="password"
									bind:value={openRouterKey}
									placeholder="sk-or-..."
									class="flex-1 rounded-md border border-gray-300 bg-white px-3 py-2 text-sm focus:border-transparent focus:ring-2 focus:ring-orange-500"
								/>
								<button
									class="rounded-md border border-gray-300 bg-white px-3 py-2 text-gray-600 hover:bg-gray-50"
								>
									<Key class="h-4 w-4" />
								</button>
							</div>
							<p class="mt-2 text-xs text-gray-400">Utilisée pour la génération d'idées (LLM).</p>
						</div>

						<!-- GetLate -->
						<div class="rounded-lg border border-gray-200 bg-gray-50/50 p-4">
							<label class="mb-2 block text-sm font-semibold text-gray-700">Clé API GetLate</label>
							<div class="flex gap-2">
								<input
									type="password"
									bind:value={getLateKey}
									placeholder="gl_live_..."
									class="flex-1 rounded-md border border-gray-300 bg-white px-3 py-2 text-sm focus:border-transparent focus:ring-2 focus:ring-orange-500"
								/>
								<button
									class="rounded-md border border-gray-300 bg-white px-3 py-2 text-gray-600 hover:bg-gray-50"
								>
									<Key class="h-4 w-4" />
								</button>
							</div>
							<p class="mt-2 text-xs text-gray-400">Permet de gérer jusqu'à 13 plateformes RS.</p>
						</div>
					</div>
				</div>

				<!-- Section 2: Plateformes -->
				<div class="rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
					<div class="mb-6 flex items-center justify-between">
						<div>
							<h2 class="text-xl font-bold text-gray-800">Plateformes Actives</h2>
							<p class="text-sm text-gray-500">Sélectionnez les réseaux connectés via GetLate.</p>
						</div>
						<button
							on:click={saveIntegrations}
							class="rounded-lg bg-orange-500 px-4 py-2 text-sm font-medium text-white shadow-sm transition-colors hover:bg-orange-600"
						>
							Sauvegarder
						</button>
					</div>

					<div class="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
						{#each platforms as platform, index}
							<div
								class="flex items-center justify-between rounded-lg border border-gray-200 p-4 transition-colors hover:border-orange-200"
							>
								<div class="flex items-center gap-3">
									<div
										class="flex h-10 w-10 items-center justify-center rounded-full bg-gray-100 text-xs font-bold text-gray-600"
									>
										{platform.name.substring(0, 2).toUpperCase()}
									</div>
									<span class="font-medium text-gray-700">{platform.name}</span>
								</div>

								<!-- Toggle Switch Custom -->
								<button
									on:click={() => togglePlatform(index)}
									class="relative inline-flex h-6 w-11 flex-shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors duration-200 ease-in-out focus:ring-2 focus:ring-orange-500 focus:ring-offset-2 focus:outline-none {platform.active
										? 'bg-orange-500'
										: 'bg-gray-200'}"
								>
									<span
										class="pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow ring-0 transition duration-200 ease-in-out {platform.active
											? 'translate-x-5'
											: 'translate-x-0'}"
									/>
								</button>
							</div>
						{/each}
					</div>
				</div>
			</div>
		{/if}
	</div>
</div>
