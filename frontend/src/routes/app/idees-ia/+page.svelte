<script lang="ts">
	import { Sparkles, Bot, Facebook, Linkedin, Plus, Trash2, CheckCircle } from '@lucide/svelte';

	// Variables pour le formulaire
	let department = 'Inov CGA';
	let aiModel = 'Meta Llama 3.1 8B (Free)';
	let network = 'Les deux (FB & LinkedIn)';
	let contentType = 'Tous types';
	let instructions = '';

	// État de chargement et résultats
	let isGenerating = false;
	let ideas: Array<{ id: number; title: string; content: string; platform: string }> = [];

	const departments = ['Inov CGA', 'Inov Tech', 'Inov Learn', 'Inov Agri'];
	const models = ['meta-llama/llama-3.3-70b-instruct:free', 'google/gemma-3-27b-it:free', 'deepseek/deepseek-r1-0528:free'];
	const networks = ['Les deux (FB & LinkedIn)', 'Facebook uniquement', 'LinkedIn uniquement'];
	const types = ['Tous types', 'Texte seul', 'Educatifs/informatifs', 'Services & solutions', 'Interactifs', 'Image + Texte', 'Vidéo courte'];

// --- 1. Ajoute cette fonction pour traiter le texte de l'IA ---
function parseAIResponse(text: string) {
  // On découpe le texte par retour à la ligne
  const lines = text.split('\n');

  // On nettoie chaque ligne
  const cleanIdeas = lines
    .map(line => line.trim()) // Enlever les espaces au début/fin
    .filter(line => line.length > 0) // Enlever les lignes vides
    .map(line => {
      // Cette expression régulière (Regex) enlève les débuts de ligne inutiles comme :
      // "1. ", "* ", "- ", "1) "
      return line.replace(/^(\d+\.|\d+\)|\*|\-)\s*/, '');
    })
    // On filtre les phrases trop courtes (genre "Voici 3 idées :")
    .filter(line => line.length > 10); 

  return cleanIdeas;
}

async function generateIdeas() {
  isGenerating = true;
  ideas = [];

  // On n'a plus besoin de la clé ici ! Python s'en charge.
  // const apiKey = localStorage.getItem('openrouter_key'); 

  try {
    // On appelle TON backend Python
    const response = await fetch("http://localhost:8000/generate-ideas", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      // On envoie toutes les variables du formulaire
      body: JSON.stringify({
        department: department,
        network: network,
        contentType: contentType,
        instructions: instructions,
        aiModel: aiModel
      })
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || "Erreur du serveur Python");
    }

    const data = await response.json();
    
    // Le format de réponse est le même qu'avant (data.choices...)
    const rawText = data.choices[0].message.content;
    const parsedIdeas = parseAIResponse(rawText);
    
    const targetPlatform = network.includes('LinkedIn') ? 'LinkedIn' : 'Facebook';

    ideas = parsedIdeas.map((text, index) => ({
      id: Date.now() + index,
      title: `Idée #${index + 1} (${contentType})`,
      content: text,
      platform: targetPlatform
    }));

    if (ideas.length === 0) {
       ideas = [{ id: Date.now(), title: "Résultat brut", content: rawText, platform: targetPlatform }];
    }

  } catch (error) {
    console.error(error);
    alert("Erreur : " + error.message);
  } finally {
    isGenerating = false;
  }
}

async function useIdea(idea) {
  try {
    const response = await fetch("http://localhost:8000/save-content", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title: idea.title,
        content: idea.content,
        department: department, 
        platform: idea.platform
      })
    });

    if (!response.ok) {
      // --- C'EST ICI QU'ON CAPTURE L'ERREUR PRÉCISE ---
      const errorData = await response.json();
      throw new Error(errorData.detail || "Erreur inconnue du serveur");
    }

    // Succès
    ideas = ideas.filter(i => i.id !== idea.id);
    alert("✅ Idée sauvegardée !");
    
  } catch (error) {
    console.error(error);
    // Maintenant l'alerte affichera le message technique de Python
    alert("Erreur Python : " + error.message);
  }
}
</script>

<div class="space-y-6">
	<!-- Header -->
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-2xl font-bold text-gray-800">Générateur d'Idées IA</h1>
			<p class="mt-1 text-sm text-gray-500">
				Configurez l'IA pour obtenir des suggestions de posts optimisées.
			</p>
		</div>
		<div
			class="flex items-center gap-2 rounded-lg bg-orange-50 px-4 py-2 text-sm font-medium text-orange-600"
		>
			<Bot class="h-4 w-4" />
			Modèle : {aiModel}
		</div>
	</div>

	<!-- Zone de Configuration -->
	<div class="rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
		<div class="mb-6 grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-4">
			<!-- Département -->
			<div class="space-y-2">
				<label class="text-sm font-semibold text-gray-700">Département</label>
				<div class="relative">
					<select
						bind:value={department}
						class="w-full appearance-none rounded-lg border border-gray-300 bg-gray-50 px-4 py-3 pr-8 text-gray-700 focus:border-transparent focus:ring-2 focus:ring-orange-500 focus:outline-none"
					>
						{#each departments as dept}
							<option value={dept}>{dept}</option>
						{/each}
					</select>
					<div
						class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-2 text-gray-700"
					>
						<svg class="h-4 w-4 fill-current" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"
							><path
								d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z"
							/></svg
						>
					</div>
				</div>
			</div>

			<!-- Réseau Cible -->
			<div class="space-y-2">
				<label class="text-sm font-semibold text-gray-700">Réseau Cible</label>
				<div class="relative">
					<select
						bind:value={network}
						class="w-full appearance-none rounded-lg border border-gray-300 bg-gray-50 px-4 py-3 pr-8 text-gray-700 focus:border-transparent focus:ring-2 focus:ring-orange-500 focus:outline-none"
					>
						{#each networks as net}
							<option value={net}>{net}</option>
						{/each}
					</select>
					<div
						class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-2 text-gray-700"
					>
						<svg class="h-4 w-4 fill-current" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"
							><path
								d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z"
							/></svg
						>
					</div>
				</div>
			</div>

			<!-- Type de Contenu -->
			<div class="space-y-2">
				<label class="text-sm font-semibold text-gray-700">Type de Contenu</label>
				<div class="relative">
					<select
						bind:value={contentType}
						class="w-full appearance-none rounded-lg border border-gray-300 bg-gray-50 px-4 py-3 pr-8 text-gray-700 focus:border-transparent focus:ring-2 focus:ring-orange-500 focus:outline-none"
					>
						{#each types as type}
							<option value={type}>{type}</option>
						{/each}
					</select>
					<div
						class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-2 text-gray-700"
					>
						<svg class="h-4 w-4 fill-current" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"
							><path
								d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z"
							/></svg
						>
					</div>
				</div>
			</div>

			<!-- Modèle IA -->
			<div class="space-y-2">
				<label class="text-sm font-semibold text-gray-700">Modèle IA</label>
				<div class="relative">
					<select
						bind:value={aiModel}
						class="w-full appearance-none rounded-lg border border-gray-300 bg-gray-50 px-4 py-3 pr-8 text-gray-700 focus:border-transparent focus:ring-2 focus:ring-orange-500 focus:outline-none"
					>
						{#each models as model}
							<option value={model}>{model}</option>
						{/each}
					</select>
					<div
						class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-2 text-gray-700"
					>
						<svg class="h-4 w-4 fill-current" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"
							><path
								d="M9.293 12.95l.707.707L15.657 8l-1.414-1.414L10 10.828 5.757 6.586 4.343 8z"
							/></svg
						>
					</div>
				</div>
			</div>
		</div>

		<!-- Instructions Supplémentaires -->
		<div class="mb-6">
			<label class="mb-2 block text-sm font-semibold text-gray-700"
				>Instructions supplémentaires (Optionnel)</label
			>
			<textarea
				bind:value={instructions}
				placeholder="Ex: Insister sur l'aspect écologique, utiliser un ton humoristique..."
				class="h-24 w-full resize-none rounded-lg border border-gray-300 bg-gray-50 p-3 focus:border-transparent focus:ring-2 focus:ring-orange-500 focus:outline-none"
			></textarea>
		</div>

		<!-- Bouton Générer -->
		<button
			on:click={generateIdeas}
			disabled={isGenerating}
			class="flex w-full items-center justify-center gap-2 rounded-lg bg-orange-500 px-8 py-3 font-bold text-white shadow-md transition-all duration-200 hover:bg-orange-600 hover:shadow-lg disabled:cursor-not-allowed disabled:opacity-50 md:w-auto"
		>
			{#if isGenerating}
				<svg
					class="h-5 w-5 animate-spin text-white"
					xmlns="http://www.w3.org/2000/svg"
					fill="none"
					viewBox="0 0 24 24"
				>
					<circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"
					></circle>
					<path
						class="opacity-75"
						fill="currentColor"
						d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
					></path>
				</svg>
				Génération en cours...
			{:else}
				<Sparkles class="h-5 w-5" />
				Générer des idées
			{/if}
		</button>
	</div>

	<!-- Zone de Résultats -->
	{#if ideas.length > 0}
		<div class="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
			{#each ideas as idea}
				<div
					class="group relative rounded-xl border border-gray-200 bg-white p-6 shadow-sm transition-shadow hover:shadow-md"
				>
					<!-- Badge Plateforme -->
					<div class="mb-4 flex items-start justify-between">
						<span
							class="inline-flex items-center gap-1 rounded-full px-2.5 py-0.5 text-xs font-medium {idea.platform ===
							'Facebook'
								? 'bg-blue-100 text-blue-800'
								: 'bg-blue-50 text-blue-700'}"
						>
							{#if idea.platform === 'Facebook'}
								<Facebook class="h-3 w-3" />
							{:else}
								<Linkedin class="h-3 w-3" />
							{/if}
							{idea.platform}
						</span>
					</div>

					<h3 class="mb-2 text-lg font-bold text-gray-800">{idea.title}</h3>
					<p class="mb-4 line-clamp-3 text-sm text-gray-600">{idea.content}</p>

					<div class="mt-auto flex items-center gap-2 border-t border-gray-100 pt-4">
						<button
							on:click={() => useIdea(idea)}
							class="flex flex-1 items-center justify-center gap-1 rounded-lg bg-orange-50 py-2 text-sm font-semibold text-orange-600 transition-colors hover:bg-orange-100"
						>
							<CheckCircle class="h-4 w-4" />
							Utiliser
						</button>
						<button
							class="rounded-lg p-2 text-gray-400 transition-colors hover:bg-red-50 hover:text-red-500"
						>
							<Trash2 class="h-4 w-4" />
						</button>
					</div>
				</div>
			{/each}
		</div>
	{:else if !isGenerating}
		<!-- État vide -->
		<div class="rounded-xl border-2 border-dashed border-gray-200 bg-white py-12 text-center">
			<Bot class="mx-auto mb-3 h-12 w-12 text-gray-300" />
			<p class="font-medium text-gray-500">Prêt à créer ?</p>
			<p class="text-sm text-gray-400">
				Sélectionnez un département et cliquez sur "Générer" pour obtenir des idées.
			</p>
		</div>
	{/if}
</div>
