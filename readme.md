# Resposta 1:
  - A conversão para escala de cinza é importante porque reduz a complexidade da imagem.
  - Em vez de trabalhar com 3 canais de cor (BGR), passamos a trabalhar com apenas 1 canal de intensidade. Isso facilita análises como histograma, threshold, segmentação e detecção de contornos, além de deixar o processamento mais simples e rápido.

# Resposta 2:
  - O histograma revela como os níveis de intensidade dos pixels estão distribuídos na imagem.
  - Com ele, conseguimos perceber se a imagem está mais clara, mais escura, com bom contraste ou com intensidades concentradas em uma faixa pequena. Isso ajuda a entender qual técnica de segmentação pode funcionar melhor.

# Resposta 3:
  - A morfologia é aplicada antes da detecção de contornos para melhorar a qualidade da segmentação. Ela ajuda a remover ruídos pequenos, separar regiões indevidas ou suavizar falhas no objeto segmentado. Isso evita a detecção de contornos errados e melhora a contagem.

# Resposta 4:
  - Um cenário real de aplicação desse sistema seria a contagem de produtos em uma esteira de mercado por exemplo; onde a câmera captura a imagem dos itens e o sistema identifica quantos e quais objetos estão presentes. 

# Integrantes: 
  - João Saborido / RM: 98184
  - Matheus Haruo / RM: 97663