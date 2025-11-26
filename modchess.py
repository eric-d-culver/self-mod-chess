import pygame, sys
from pygame.locals import *

# mouse buttons
LEFTBUTTON = 1

# colors
BACKGROUND = (255, 255, 255)
BLACKSQUARES = (209, 139, 71)
WHITESQUARES = (255, 206, 158)
MOVETOSQUARES = (255, 0, 0)
MOVEFROMSQUARES = (0, 0, 255)

# board info
BOARD = pygame.Rect(20, 20, 260, 260)
X_SQUARES = 8
Y_SQUARES = 8
DELTA_X = BOARD.width/X_SQUARES
DELTA_Y = BOARD.height/Y_SQUARES

# piece images (will be loaded in game_init after pygame.init())
WPAWN = None
WKNIGHT = None
WBISHOP = None
WROOK = None
WQUEEN = None
WKING = None
BPAWN = None
BKNIGHT = None
BBISHOP = None
BROOK = None
BQUEEN = None
BKING = None

# loads piece images
def loadPieceImages():
	"""Load all piece images. Must be called after pygame.init()."""
	global WPAWN, WKNIGHT, WBISHOP, WROOK, WQUEEN, WKING
	global BPAWN, BKNIGHT, BBISHOP, BROOK, BQUEEN, BKING
	
	WPAWN = pygame.image.load('sprites/w_Pawn.png')
	WKNIGHT = pygame.image.load('sprites/w_Knight.png')
	WBISHOP = pygame.image.load('sprites/w_Bishop.png')
	WROOK = pygame.image.load('sprites/w_Rook.png')
	WQUEEN = pygame.image.load('sprites/w_Queen.png')
	WKING = pygame.image.load('sprites/w_King.png')
	WPAWN = pygame.transform.smoothscale(WPAWN, (DELTA_X, DELTA_Y))
	WKNIGHT = pygame.transform.smoothscale(WKNIGHT, (DELTA_X, DELTA_Y))
	WBISHOP = pygame.transform.smoothscale(WBISHOP, (DELTA_X, DELTA_Y))
	WROOK = pygame.transform.smoothscale(WROOK, (DELTA_X, DELTA_Y))
	WQUEEN = pygame.transform.smoothscale(WQUEEN, (DELTA_X, DELTA_Y))
	WKING = pygame.transform.smoothscale(WKING, (DELTA_X, DELTA_Y))
	
	BPAWN = pygame.image.load('sprites/b_Pawn.png')
	BKNIGHT = pygame.image.load('sprites/b_Knight.png')
	BBISHOP = pygame.image.load('sprites/b_Bishop.png')
	BROOK = pygame.image.load('sprites/b_Rook.png')
	BQUEEN = pygame.image.load('sprites/b_Queen.png')
	BKING = pygame.image.load('sprites/b_King.png')
	BPAWN = pygame.transform.smoothscale(BPAWN, (DELTA_X, DELTA_Y))
	BKNIGHT = pygame.transform.smoothscale(BKNIGHT, (DELTA_X, DELTA_Y))
	BBISHOP = pygame.transform.smoothscale(BBISHOP, (DELTA_X, DELTA_Y))
	BROOK = pygame.transform.smoothscale(BROOK, (DELTA_X, DELTA_Y))
	BQUEEN = pygame.transform.smoothscale(BQUEEN, (DELTA_X, DELTA_Y))
	BKING = pygame.transform.smoothscale(BKING, (DELTA_X, DELTA_Y))

# pieceArray contains location of pieces
pieceArray = [ [0]*X_SQUARES for _ in range(Y_SQUARES) ]
# movesArray contains current possible moves
movesArray = [ [0]*X_SQUARES for _ in range(Y_SQUARES) ]
# piecePicked boolean if piece currently highlighted
piecePicked = False
# selectedPiecePos stores (x, y) of currently selected piece
selectedPiecePos = None
# currentTurn: 1 for white, -1 for black
currentTurn = 1

# converts num to sprite
def piece(num):
	if num == 1:
		return WPAWN
	elif num == 2:
		return WKNIGHT
	elif num == 3:
		return WBISHOP
	elif num == 4:
		return WROOK
	elif num == 5:
		return WQUEEN
	elif num == 6:
		return WKING
	elif num == -1:
		return BPAWN
	elif num == -2:
		return BKNIGHT
	elif num == -3:
		return BBISHOP
	elif num == -4:
		return BROOK
	elif num == -5:
		return BQUEEN
	elif num == -6:
		return BKING

# draws board
def drawBoard(surface, where, color):
	if color == 0:
		pygame.draw.rect(surface, WHITESQUARES, where + (DELTA_X, DELTA_Y))
	else:
		pygame.draw.rect(surface, BLACKSQUARES, where + (DELTA_X, DELTA_Y))

# draws highlighted squares (current selected piece and possible moves)
def drawHighlights(surface, where, move):
	if move == 1:
		pygame.draw.rect(surface, MOVETOSQUARES, where + (DELTA_X, DELTA_Y))
	elif move == -1:
		pygame.draw.rect(surface, MOVEFROMSQUARES, where + (DELTA_X, DELTA_Y))

# draws pieces
def drawPieces(surface, where, pieceNum):
	if pieceNum != 0:
		surface.blit(piece(pieceNum), where)

# draws game
def draw_game(surface):
	surface.fill(BACKGROUND)
	for i in range(X_SQUARES):
		for j in range(Y_SQUARES):
			here = (BOARD.left + i*DELTA_X, BOARD.top + j*DELTA_Y)
			drawBoard(surface, here, (i+j)%2)
			drawHighlights(surface, here,  movesArray[i][j])
			drawPieces(surface, here, pieceArray[i][j])
	pygame.display.update()


# converts screen coordinates to board coordinates
def screenToBoard(screenX, screenY):
	"""Convert screen coordinates to board (x, y) coordinates."""
	if not BOARD.collidepoint(screenX, screenY):
		return None
	boardX = int((screenX - BOARD.left) / DELTA_X)
	boardY = int((screenY - BOARD.top) / DELTA_Y)
	if 0 <= boardX < X_SQUARES and 0 <= boardY < Y_SQUARES:
		return (boardX, boardY)
	return None

# gets the piece type (ignoring color)
def getPieceType(piece):
	"""Get piece type: 1=pawn, 2=knight, 3=bishop, 4=rook, 5=queen, 6=king."""
	return abs(piece)

# gets the piece color: 1 for white, -1 for black, 0 for empty
def getPieceColor(piece):
	"""Get piece color: 1=white, -1=black, 0=empty."""
	if piece == 0:
		return 0
	return 1 if piece > 0 else -1

# finds all pieces of a given type on the board
def findAllPiecesOfType(pieceType):
	"""Find all positions of pieces of a given type (both colors)."""
	positions = []
	for x in range(X_SQUARES):
		for y in range(Y_SQUARES):
			if getPieceType(pieceArray[x][y]) == pieceType:
				positions.append((x, y))
	return positions

# finds all pieces that affect queen movement (rooks, bishops, queens)
def findAllQueenAffectingPieces():
	"""Find all positions of rooks, bishops, and queens (both colors)."""
	positions = []
	for x in range(X_SQUARES):
		for y in range(Y_SQUARES):
			pieceType = getPieceType(pieceArray[x][y])
			if pieceType in [3, 4, 5]:  # bishop, rook, queen
				positions.append((x, y))
	return positions

# calculates movement pattern for pawn based on positions of all pawns
def calculatePawnMovement(piecePositions):
	"""
	Calculate movement pattern for pawns based on positions of all pawns.
	Movement depends on the furthest distance forward any pawn has gotten.
	Returns a list of (dx, dy) movement vectors.
	This is where the self-modifying logic happens for pawns!
	"""
	if not piecePositions:
		return []
	
	# Pawns start at y=1 (white) and y=6 (black)
	# Forward for white is increasing y, forward for black is decreasing y
	whiteStartY = 1
	blackStartY = 6
	
	# Find furthest forward distance for each color
	maxWhiteForward = 0  # Distance forward from starting position
	maxBlackForward = 0  # Distance forward from starting position
	
	for x, y in piecePositions:
		piece = pieceArray[x][y]
		pieceColor = getPieceColor(piece)
		
		if pieceColor == 1:  # White pawn
			forwardDistance = y - whiteStartY
			maxWhiteForward = max(maxWhiteForward, forwardDistance)
		elif pieceColor == -1:  # Black pawn
			forwardDistance = blackStartY - y
			maxBlackForward = max(maxBlackForward, forwardDistance)
	
	# Use the maximum forward distance to determine available movements
	# The further forward pieces have gotten, the more movement options available
	maxForward = max(maxWhiteForward, maxBlackForward)
	
	movements = []
	
	# Base movement: can always move forward
	if maxForward >= 0:
		movements.append((0, 1))   # White forward
		movements.append((0, -1))  # Black forward
	
	# Additional movement options based on forward progress
	if maxForward >= 1:
		movements.append((1, 0))   # Right
		movements.append((-1, 0))  # Left
	
	if maxForward >= 2:
		movements.append((1, 1))   # Forward-right
		movements.append((-1, 1))  # Forward-left
		movements.append((1, -1))  # Backward-right
		movements.append((-1, -1)) # Backward-left
	
	return movements

# calculates movement pattern for knight based on positions of all knights
def calculateKnightMovement(piecePositions):
	"""
	Calculate movement pattern for knights based on positions of all knights.
	Returns a list of (dx, dy) movement vectors.
	This is where the self-modifying logic happens for knights!
	"""
	if not piecePositions:
		return []
	
	# Get the center of mass of all knights
	avgX = sum(pos[0] for pos in piecePositions) / len(piecePositions)
	avgY = sum(pos[1] for pos in piecePositions) / len(piecePositions)
	
	# Movement pattern based on knight distribution
	movements = []
	for pos in piecePositions:
		dx = pos[0] - avgX
		dy = pos[1] - avgY
		if dx != 0 or dy != 0:
			# Normalize direction
			norm = max(abs(dx), abs(dy))
			if norm > 0:
				movements.append((int(dx/norm), int(dy/norm)))
	
	# If no unique directions, use default knight movement
	if not movements:
		movements = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
	
	return movements

# calculates movement pattern for bishop based on positions of all bishops
def calculateBishopMovement(piecePositions):
	"""
	Calculate movement pattern for bishops based on positions of all bishops.
	Returns a list of (dx, dy) movement vectors.
	This is where the self-modifying logic happens for bishops!
	"""
	if not piecePositions:
		return []
	
	# Get the center of mass of all bishops
	avgX = sum(pos[0] for pos in piecePositions) / len(piecePositions)
	avgY = sum(pos[1] for pos in piecePositions) / len(piecePositions)
	
	# Movement pattern based on bishop distribution
	movements = []
	for pos in piecePositions:
		dx = pos[0] - avgX
		dy = pos[1] - avgY
		if dx != 0 or dy != 0:
			# Normalize direction
			norm = max(abs(dx), abs(dy))
			if norm > 0:
				movements.append((int(dx/norm), int(dy/norm)))
	
	# If no unique directions, use default bishop movement
	if not movements:
		movements = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
	
	return movements

# calculates movement pattern for rook based on positions of all rooks
def calculateRookMovement(piecePositions):
	"""
	Calculate movement pattern for rooks based on positions of all rooks.
	Movement depends on the furthest distance forward any rook has gotten.
	Returns a list of (dx, dy) movement vectors.
	This is where the self-modifying logic happens for rooks!
	"""
	if not piecePositions:
		return []
	
	# Rooks start at y=0 (white) and y=7 (black)
	# Forward for white is increasing y, forward for black is decreasing y
	whiteStartY = 0
	blackStartY = 7
	
	# Find furthest forward distance for each color
	maxWhiteForward = 0  # Distance forward from starting position
	maxBlackForward = 0  # Distance forward from starting position
	
	for x, y in piecePositions:
		piece = pieceArray[x][y]
		pieceColor = getPieceColor(piece)
		
		if pieceColor == 1:  # White rook
			forwardDistance = y - whiteStartY
			maxWhiteForward = max(maxWhiteForward, forwardDistance)
		elif pieceColor == -1:  # Black rook
			forwardDistance = blackStartY - y
			maxBlackForward = max(maxBlackForward, forwardDistance)
	
	# Use the maximum forward distance to determine available movements
	# The further forward pieces have gotten, the more movement options available
	maxForward = max(maxWhiteForward, maxBlackForward)
	
	movements = []
	
	# Base movement: can always move horizontally and vertically
	if maxForward >= 0:
		movements.append((-1, 0))  # Left
		movements.append((1, 0))    # Right
		movements.append((0, -1))   # Backward (for white), Forward (for black)
		movements.append((0, 1))    # Forward (for white), Backward (for black)
	
	# Additional movement options based on forward progress
	if maxForward >= 1:
		movements.append((-1, -1))  # Diagonal backward-left
		movements.append((1, -1))   # Diagonal backward-right
		movements.append((-1, 1))   # Diagonal forward-left
		movements.append((1, 1))    # Diagonal forward-right
	
	if maxForward >= 2:
		# Can move like a knight in some directions
		movements.append((-2, -1))
		movements.append((-2, 1))
		movements.append((2, -1))
		movements.append((2, 1))
		movements.append((-1, -2))
		movements.append((-1, 2))
		movements.append((1, -2))
		movements.append((1, 2))
	
	return movements

# calculates movement pattern for queen based on positions of rooks, bishops, and queens
def calculateQueenMovement(piecePositions):
	"""
	Calculate movement pattern for queens based on positions of all rooks, bishops, and queens.
	Returns a list of (dx, dy) movement vectors.
	This is where the self-modifying logic happens for queens!
	"""
	if not piecePositions:
		return []
	
	# Get the center of mass of all rooks, bishops, and queens
	avgX = sum(pos[0] for pos in piecePositions) / len(piecePositions)
	avgY = sum(pos[1] for pos in piecePositions) / len(piecePositions)
	
	# Movement pattern based on distribution
	movements = []
	for pos in piecePositions:
		dx = pos[0] - avgX
		dy = pos[1] - avgY
		if dx != 0 or dy != 0:
			# Normalize direction
			norm = max(abs(dx), abs(dy))
			if norm > 0:
				movements.append((int(dx/norm), int(dy/norm)))
	
	# If no unique directions, use default queen movement
	if not movements:
		movements = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
	
	return movements

# calculates movement pattern for king based on positions of all kings
def calculateKingMovement(piecePositions):
	"""
	Calculate movement pattern for kings based on positions of all kings.
	Returns a list of (dx, dy) movement vectors.
	This is where the self-modifying logic happens for kings!
	"""
	if not piecePositions:
		return []
	
	# Get the center of mass of all kings
	avgX = sum(pos[0] for pos in piecePositions) / len(piecePositions)
	avgY = sum(pos[1] for pos in piecePositions) / len(piecePositions)
	
	# Movement pattern based on king distribution
	movements = []
	for pos in piecePositions:
		dx = pos[0] - avgX
		dy = pos[1] - avgY
		if dx != 0 or dy != 0:
			# Normalize direction
			norm = max(abs(dx), abs(dy))
			if norm > 0:
				movements.append((int(dx/norm), int(dy/norm)))
	
	# If no unique directions, use default king movement
	if not movements:
		movements = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
	
	return movements

# calculates movement pattern based on positions of related pieces
def calculateMovementPattern(pieceType, piecePositions):
	"""
	Calculate movement pattern based on positions of related pieces.
	Returns a list of (dx, dy) movement vectors.
	Dispatches to piece-specific calculation functions.
	"""
	if not piecePositions:
		# If no pieces of this type exist, return empty movement
		return []
	
	# Dispatch to piece-specific functions
	if pieceType == 1:  # Pawn
		return calculatePawnMovement(piecePositions)
	elif pieceType == 2:  # Knight
		return calculateKnightMovement(piecePositions)
	elif pieceType == 3:  # Bishop
		return calculateBishopMovement(piecePositions)
	elif pieceType == 4:  # Rook
		return calculateRookMovement(piecePositions)
	elif pieceType == 5:  # Queen
		return calculateQueenMovement(piecePositions)
	elif pieceType == 6:  # King
		return calculateKingMovement(piecePositions)
	else:
		return []

# gets valid moves for a piece at position (x, y)
def getValidMoves(x, y):
	"""Get all valid moves for a piece at position (x, y)."""
	if x < 0 or x >= X_SQUARES or y < 0 or y >= Y_SQUARES:
		return []
	
	piece = pieceArray[x][y]
	if piece == 0:
		return []
	
	pieceType = getPieceType(piece)
	pieceColor = getPieceColor(piece)
	
	# Get positions of all related pieces
	if pieceType == 5:  # Queen
		relatedPositions = findAllQueenAffectingPieces()
	else:
		relatedPositions = findAllPiecesOfType(pieceType)
	
	# Calculate movement pattern based on related pieces
	movementVectors = calculateMovementPattern(pieceType, relatedPositions)
	
	# Generate valid moves
	validMoves = []
	for dx, dy in movementVectors:
		# For sliding pieces (bishop, rook, queen), check multiple squares
		if pieceType in [3, 4, 5]:  # bishop, rook, queen
			for distance in range(1, 8):
				newX = x + dx * distance
				newY = y + dy * distance
				if newX < 0 or newX >= X_SQUARES or newY < 0 or newY >= Y_SQUARES:
					break
				targetPiece = pieceArray[newX][newY]
				if targetPiece == 0:
					validMoves.append((newX, newY))
				else:
					# Can capture opponent piece
					if getPieceColor(targetPiece) != pieceColor:
						validMoves.append((newX, newY))
					break
		else:  # Non-sliding pieces (pawn, knight, king)
			newX = x + dx
			newY = y + dy
			if newX >= 0 and newX < X_SQUARES and newY >= 0 and newY < Y_SQUARES:
				targetPiece = pieceArray[newX][newY]
				if targetPiece == 0 or getPieceColor(targetPiece) != pieceColor:
					validMoves.append((newX, newY))
	
	return validMoves

# clears the moves array
def clearMoves():
	"""Clear all move highlights."""
	for x in range(X_SQUARES):
		for y in range(Y_SQUARES):
			movesArray[x][y] = 0

# initializes the chess board with starting positions
def initializeBoard():
	"""Set up the initial chess board."""
	global pieceArray
	# White pieces (positive numbers)
	pieceArray[0][0] = 4  # Rook
	pieceArray[1][0] = 2  # Knight
	pieceArray[2][0] = 3  # Bishop
	pieceArray[3][0] = 5  # Queen
	pieceArray[4][0] = 6  # King
	pieceArray[5][0] = 3  # Bishop
	pieceArray[6][0] = 2  # Knight
	pieceArray[7][0] = 4  # Rook
	for i in range(8):
		pieceArray[i][1] = 1  # Pawns
	
	# Black pieces (negative numbers)
	pieceArray[0][7] = -4  # Rook
	pieceArray[1][7] = -2  # Knight
	pieceArray[2][7] = -3  # Bishop
	pieceArray[3][7] = -5  # Queen
	pieceArray[4][7] = -6  # King
	pieceArray[5][7] = -3  # Bishop
	pieceArray[6][7] = -2  # Knight
	pieceArray[7][7] = -4  # Rook
	for i in range(8):
		pieceArray[i][6] = -1  # Pawns

# processes clicks
def processClick(where):
	"""Handle mouse clicks on the board."""
	global selectedPiecePos, currentTurn, piecePicked
	
	boardPos = screenToBoard(where[0], where[1])
	if boardPos is None:
		return
	
	x, y = boardPos
	
	# If we have a selected piece, try to move it
	if selectedPiecePos is not None:
		selX, selY = selectedPiecePos
		validMoves = getValidMoves(selX, selY)
		
		if (x, y) in validMoves:
			# Check if we're capturing an opponent's piece
			targetPiece = pieceArray[x][y]
			if targetPiece != 0:
				# We're capturing - the piece at destination will be overwritten
				pass  # Capture is handled by overwriting below
			
			# Make the move (this handles both regular moves and captures)
			pieceArray[x][y] = pieceArray[selX][selY]
			pieceArray[selX][selY] = 0
			# Switch turns
			currentTurn = -currentTurn
			# Clear selection
			selectedPiecePos = None
			piecePicked = False
			clearMoves()
		else:
			# Try selecting a new piece
			clickedPiece = pieceArray[x][y]
			if clickedPiece != 0 and getPieceColor(clickedPiece) == currentTurn:
				selectedPiecePos = (x, y)
				piecePicked = True
				clearMoves()
				movesArray[x][y] = -1  # Highlight selected piece
				validMoves = getValidMoves(x, y)
				for moveX, moveY in validMoves:
					movesArray[moveX][moveY] = 1  # Highlight valid moves
			else:
				# Deselect
				selectedPiecePos = None
				piecePicked = False
				clearMoves()
	else:
		# No piece selected, try to select one
		clickedPiece = pieceArray[x][y]
		if clickedPiece != 0 and getPieceColor(clickedPiece) == currentTurn:
			selectedPiecePos = (x, y)
			piecePicked = True
			clearMoves()
			movesArray[x][y] = -1  # Highlight selected piece
			validMoves = getValidMoves(x, y)
			for moveX, moveY in validMoves:
				movesArray[moveX][moveY] = 1  # Highlight valid moves

# initializes game
def game_init():
	pygame.init()
	display = pygame.display.set_mode((300, 300))
	pygame.display.set_caption('Self-Modifying Chess')
	loadPieceImages()
	initializeBoard()
	return display

# main loop
def game_main_loop(display):
	while True:
		draw_game(display)
		for event in pygame.event.get():
			if event.type == QUIT:
				game_quit()
			elif event.type == MOUSEBUTTONDOWN and event.button == LEFTBUTTON:
				processClick(event.pos)
				#print(event)

# quits game
def game_quit():
	pygame.quit()
	sys.exit()

DISPLAYSURF = game_init()
game_main_loop(DISPLAYSURF)
