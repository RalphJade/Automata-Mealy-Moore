#The Mealy machine provided does not correctly print 'a' for every occurrence of the sequence "01" in the input string. Specifically, the transition from state C on input '0' goes to state A with output 'b', which causes the machine to miss some "01" sequences. For example, when processing the input "010101", the machine outputs only two 'a's instead of three, as it fails to detect the second "01" sequence after being in state C. 

#From state C on input '0', now go to state B with output 'b' (instead of going to state A).
class MealyMachine:
    def __init__(self):
        self.state = 'A'  # Initial state
        self.transitions = {
            'A': {'0': ('B', 'b'), '1': ('A', 'b')},
            'B': {'0': ('B', 'b'), '1': ('C', 'a')},
            'C': {'0': ('B', 'b'), '1': ('C', 'b')}
        }
    
    def reset(self):
        """Reset the machine to initial state"""
        self.state = 'A'
    
    def process_input(self, input_char):
        """Process a single input character and return output"""
        if input_char not in ['0', '1']:
            raise ValueError("Input must be '0' or '1'")
        
        next_state, output = self.transitions[self.state][input_char]
        self.state = next_state
        return output
    
    def process_string(self, input_string):
        """Process an entire input string and return all outputs"""
        outputs = []
        for char in input_string:
            output = self.process_input(char)
            outputs.append(output)
        return outputs
    
    def process_and_display(self, input_string):
        """Process input string and display results"""
        outputs = self.process_string(input_string)
        
        print(f"Input: {input_string}")
        print(f"All outputs: {' '.join(outputs)}")
        
        # Count and display only 'a' outputs (sequence detections)
        a_count = outputs.count('a')
        a_outputs = [out for out in outputs if out == 'a']
        print(f"Sequence '01' detected {a_count} times: {' '.join(a_outputs)}")
        print()
        
        return outputs

#example usage
test_machine = MealyMachine()
test_inputs = ["010101", "000111", "1010101"]

print("=== Testing Mealy Machine ===")
for test_input in test_inputs:
    test_machine.process_and_display(test_input)
    test_machine.reset()


class OnesComplementMealy:
    def __init__(self):
        self.state = 'A'
        self.transitions = {
            'A': {'0': ('A', '1'), '1': ('B', '0')},  
            'B': {'0': ('B', '1'), '1': ('B', '0')}
        }
    
    def reset(self):
        self.state = 'A'
    
    def process_input(self, input_char):
        if input_char not in ['0', '1']:
            raise ValueError("Input must be '0' or '1'")
        next_state, output = self.transitions[self.state][input_char]
        self.state = next_state
        return output
    
    def convert_ones_complement(self, binary_string):
        outputs = []
        for char in binary_string:
            output = self.process_input(char)
            outputs.append(output)
        self.reset()
        return ''.join(outputs)


class TwosComplementMealy:
    def __init__(self):
        self.state = 'A'
        self.transitions = {
            'A': {'0': ('A', '0'), '1': ('B', '1')},
            'B': {'0': ('B', '1'), '1': ('C', '0')},
            'C': {'0': ('B', '1'), '1': ('C', '0')}
        }
    
    def reset(self):
        self.state = 'A'
    
    def process_input(self, input_char):
        if input_char not in ['0', '1']:
            raise ValueError("Input must be '0' or '1'")
        next_state, output = self.transitions[self.state][input_char]
        self.state = next_state
        return output
    
    def convert_twos_complement(self, binary_string):
        outputs = []
        for char in binary_string:
            output = self.process_input(char)
            outputs.append(output)
        self.reset()
        return ''.join(outputs)
    
def main():
    ones_machine = OnesComplementMealy()
    twos_machine = TwosComplementMealy()
    
    print("=== Mealy Machine: 1's and 2's Complement Conversion ===")
    
    test_cases = [
        "0000", "0001", "0010", "0011", 
        "0100", "0101", "0110", "0111"
    ]
    
    print("Binary     | 1's Comp | 2's Comp")
    print("-----------|----------|----------")
    
    for test in test_cases:
        ones_comp = ones_machine.convert_ones_complement(test)
        twos_comp = twos_machine.convert_twos_complement(test)
        print(f"{test}       | {ones_comp}      | {twos_comp}")


if __name__ == "__main__":
    main()


class OnesComplementMoore:
    def __init__(self):
        self.state = 'A'  # Initial state
        self.state_outputs = {
            'A': '0',
            'B': '0', 
            'C': '1'
        }
        self.transitions = {
            'A': {'0': 'C', '1': 'B'},
            'B': {'0': 'C', '1': 'B'},
            'C': {'0': 'C', '1': 'B'}
        }
    
    def reset(self):
        self.state = 'A'
    
    def process_input(self, input_char):
        if input_char not in ['0', '1']:
            raise ValueError("Input must be '0' or '1'")
        
        # In Moore machine, output is determined by current state BEFORE transition
        output = self.state_outputs[self.state]
        
        # Transition to next state
        self.state = self.transitions[self.state][input_char]
        
        return output
    
    def convert_ones_complement(self, binary_string):
        outputs = []
        for char in binary_string:
            output = self.process_input(char)
            outputs.append(output)
        
        # Get output for final state
        final_output = self.state_outputs[self.state]
        outputs.append(final_output)
        
        self.reset()
        return ''.join(outputs)


class TwosComplementMoore:
    def __init__(self):
        self.state = 'A'  # Initial state
        self.state_outputs = {
            'A': '0',
            'B': '1',
            'C': '0'
        }
        self.transitions = {
            'A': {'0': 'A', '1': 'B'},
            'B': {'0': 'B', '1': 'C'},
            'C': {'0': 'B', '1': 'C'}
        }
    
    def reset(self):
        self.state = 'A'
    
    def process_input(self, input_char):
        if input_char not in ['0', '1']:
            raise ValueError("Input must be '0' or '1'")
        
        # In Moore machine, output is determined by current state BEFORE transition
        output = self.state_outputs[self.state]
        
        # Transition to next state
        self.state = self.transitions[self.state][input_char]
        
        return output
    
    def convert_twos_complement(self, binary_string):
        outputs = []
        for char in binary_string:
            output = self.process_input(char)
            outputs.append(output)
        
        # Get output for final state
        final_output = self.state_outputs[self.state]
        outputs.append(final_output)
        
        self.reset()
        return ''.join(outputs)


def main():
    ones_moore = OnesComplementMoore()
    twos_moore = TwosComplementMoore()
    
    print("=== Moore Machine: 1's and 2's Complement Conversion ===")
    
    test_cases = [
        "000", "001", "010", "011",
        "100", "101", "110", "111"
    ]
    
    print("Binary  | 1's Comp | 2's Comp")
    print("--------|----------|----------")
    
    for test in test_cases:
        ones_comp = ones_moore.convert_ones_complement(test)
        twos_comp = twos_moore.convert_twos_complement(test)
        print(f"{test}     | {ones_comp}       | {twos_comp}")

if __name__ == "__main__":
    main()